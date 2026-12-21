# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## JETM-2026-0318R1\_reviewer3\_calculations.xlsx

[Open the file](output/JETM-2026-0318R1_reviewer3_calculations.xlsx) · Excel workbook, 172 KB

**Sheet: Index**

| JETM-2026-0318R1: reviewer calculations |   |
|---|---|
| Reviewer 3. Supports the reviewer report. Built only from the authors' deposited data and bioreactor log. |   |
| How to follow it | Grey D tabs hold the deposited data unchanged. Red tabs 1 to 7 calculate from them with live formulas. Key numbers links to the result cells and lists every figure quoted in the report. |
| Example | DL/FS modulus 1.64: D Indentation and D Morphometry &gt; 2 Modulus (one row per indentation) &gt; 3 Constructs (mean per construct) &gt; 6 Donor statistics (ratio per donor, then mean and CI) &gt; Key numbers. |
| Tab | What it answers |
| Key numbers | Every number quoted in the report, beside the value the manuscript reports |
| 1 Loading | Were the constructs compressed for four weeks? Force log and thickness |
| 2 Modulus | What is the modulus once finite thickness is allowed for? |
| 3 Constructs | How much sGAG is in each construct, by wet weight, dry weight, DNA and in total? |
| 4 Medium sGAG | How much sGAG was made and lost? |
| 5 Genes | Do the chondrogenic genes rise with a stable reference gene? |
| 6 Donor statistics | Ratios, 95% CI and p with the donor as the unit; with and without HC-11 |
| 7 Correlation | Does sGAG explain stiffness? |
| 8 Layer check | Independent numerical check of the thickness correction (pasted values) |
| D tabs | Deposited data and bioreactor log, unchanged |
| Colours | Yellow = assumption or constant. Green = result. Grey fill in tab 8 = pasted numerical result. |
| Groups | FS = free swelling. DL = dynamically loaded. "4 donors" = HC-07, HC-09, HC-12, HC-14 (manuscript set). "5 donors" adds HC-11. |
| Assumptions | (1) Poisson ratio 0.5, as in the manuscript. (2) Constructs fully bonded to the glass, as in Section 2.6. (3) Dish force at or below 5 mN means no contact (S1.3). (4) All six constructs in a dish release sGAG equally. (5) Equal RNA input per reaction, as stated. |
| Statistics | One dish per donor and group, so the donor is the unit. Tests are paired t-tests on ln(DL/FS). They are not adjusted for multiple outcomes. Four or five donors give wide intervals; a wide interval is not proof of no effect. |
| Not checked | Raw force curves, standard curves, melt or efficiency data and images are not in the deposit. |

**Sheet: Key numbers**

| Key numbers quoted in the report |   |   |   |   |   |
|---|---|---|---|---|---|
| Every value is a live link to the tab named on its row. "Reported" is what the manuscript prints. A1 to A7 are the major comments in Part A. |   |   |   |   |   |
| Comment | Quantity | Reported | Re-analysis | 95% CI (donor level) | Where it comes from |
| 1  Loading delivered |   |   |   |   |   |
| A1 | Sessions with contact, each of the 4 analysed donors | 20 | 5 |   | 1 Loading, row 32 |
| A1 | Sessions with contact, HC-11 (last one marginal) | not shown | 10 |   | 1 Loading, row 32 |
| A1 | Cycles with contact per construct, 4 donors | 72,000 | 18000 |   | 1 Loading, row 34 |
| A1 | Thickest DL construct on day 7, 4 donors (mm); platen stop 1.80 | not shown | 1.78 |   | 1 Loading, 1b |
| A1 | Day 0 session mean peak force, lowest donor (mN) | not shown | 331.825 |   | 1 Loading, 1a |
| A1 | Day 0 session mean peak force, highest donor (mN) | not shown | 339.525 |   | 1 Loading, 1a |
| A1 | Day 4, lowest donor (mN) | not shown | 118.8 |   | 1 Loading, 1a |
| A1 | Day 4, highest donor (mN) | not shown | 141.8 |   | 1 Loading, 1a |
| A1 | Day 7 to 25, highest single 15 min block, 4 donors (mN) | not shown | 5 |   | 1 Loading, column G |
| A1 | Strain reached on day 4, 4 donors | 10% | 0.0416 |   | 1 Loading, row 52 |
| 2  Modulus |   |   |   |   |   |
| A2 | FS modulus, Hertz (kPa) | 19.4 | 19.4114 |   | 2 Modulus, 2a |
| A2 | DL modulus, Hertz (kPa) | 53.0 | 52.9666 |   | 2 Modulus, 2a |
| A2 | DL modulus, Hertz at 20 µm depth (kPa) | not shown | 33.6637 |   | 2 Modulus, 2a |
| A2 | FS modulus, Hertz at 20 µm depth (kPa) | not shown | 16.2661 |   | 2 Modulus, 2a |
| A2 | Contact radius at 80 µm (mm) | not shown | 0.4899 |   | 2 Modulus, row 26 |
| A2 | Contact radius / thickness, FS | not shown | 0.2651 |   | 2 Modulus, 2a |
| A2 | Contact radius / thickness, DL | not shown | 0.6016 |   | 2 Modulus, 2a |
| A2 | FS modulus, bonded layer, 4 donors (kPa) | 19.4 | 13.8132 |   | 2 Modulus, 2a |
| A2 | DL modulus, bonded layer, 4 donors (kPa) | 53.0 | 22.719 |   | 2 Modulus, 2a |
| A2 | DL/FS modulus, Hertz, donor level | 2.7 | 2.7233 | 2.07 to 3.58, p = 0.0014 | 6 Donor statistics, row 6, 4 donors |
| A2 | DL/FS modulus, bonded layer | 2.7 | 1.6446 | 1.34 to 2.02, p = 0.0045 | 6 Donor statistics, row 7, 4 donors |
| A2 | DL/FS modulus, my numerical bonded layer | 2.7 | 1.5051 | 1.24 to 1.83, p = 0.0067 | 6 Donor statistics, row 8, 4 donors |
| 3  sGAG |   |   |   |   |   |
| A3 | Wet weight FS (mg) | not shown | 50.6313 |   | 3 Constructs, 3a |
| A3 | Wet weight DL (mg) | not shown | 20.8 |   | 3 Constructs, 3a |
| A3 | Dry weight FS (mg) | not shown | 5.5762 |   | 3 Constructs, 3a |
| A3 | Dry weight DL (mg) | not shown | 5.46 |   | 3 Constructs, 3a |
| A3 | sGAG per construct FS (µg) | not shown | 206.281 |   | 3 Constructs, 3a |
| A3 | sGAG per construct DL (µg) | not shown | 204.15 |   | 3 Constructs, 3a |
| A3 | sGAG per DNA FS (µg/µg) | not shown | 31.7546 |   | 3 Constructs, 3a |
| A3 | sGAG per DNA DL (µg/µg) | not shown | 31.5632 |   | 3 Constructs, 3a |
| A3 | DL/FS sGAG per wet weight | 2.4 | 2.4128 | 2.08 to 2.80, p = 0.0003 | 6 Donor statistics, row 10, 4 donors |
| A3 | DL/FS sGAG per construct | not shown | 0.9894 | 0.93 to 1.06, p = 0.6405 | 6 Donor statistics, row 11, 4 donors |
| A3 | DL/FS sGAG per construct, all donors | not shown | 0.9855 | 0.94 to 1.03, p = 0.4246 | 6 Donor statistics, row 11, 5 donors |
| A3 | sGAG released FS (µg/construct) | not shown | 61.9972 |   | 4 Medium sGAG, 4a |
| A3 | sGAG released DL (µg/construct) | not shown | 135.748 |   | 4 Medium sGAG, 4a |
| A3 | DL/FS sGAG released | not shown | 2.1995 | 1.76 to 2.75, p = 0.0015 | 6 Donor statistics, row 19, 4 donors |
| A3 | DL/FS sGAG total (retained + released) | not shown | 1.268 | 1.14 to 1.40, p = 0.0051 | 6 Donor statistics, row 20, 4 donors |
| A3 | DL/FS sGAG released, all donors | not shown | 2.0904 | 1.70 to 2.57, p = 0.0006 | 6 Donor statistics, row 19, 5 donors |
| A3 | DL/FS sGAG total, all donors | not shown | 1.2389 | 1.13 to 1.36, p = 0.0033 | 6 Donor statistics, row 20, 5 donors |
| A3 | Share retained FS | not shown | 0.7688 |   | 4 Medium sGAG, 4a |
| A3 | Share retained DL | not shown | 0.5999 |   | 4 Medium sGAG, 4a |
| 4  Genes |   |   |   |   |   |
| A4 | GAPDH Ct shift, smallest, 4 donors (cycles) | not shown | 1.05 |   | 5 Genes, 5a |
| A4 | GAPDH Ct shift, largest, 4 donors | not shown | 1.2533 |   | 5 Genes, 5a |
| A4 | RPL13A / RNA18S, largest shift, 4 donors | not shown | 0.04 |   | 5 Genes, 5a |
| A4 | COL2A1 fold, RPL13A + RNA18S | 2.2 | 1.0006 | 0.93 to 1.07, p = 0.9808 | 6 Donor statistics, row 24, 4 donors |
| A4 | ACAN fold, RPL13A + RNA18S | 2.3 | 1.0497 | 0.99 to 1.11, p = 0.0658 | 6 Donor statistics, row 25, 4 donors |
| A4 | SOX9 fold, RPL13A + RNA18S | 2.2 | 0.9845 | 0.92 to 1.05, p = 0.5008 | 6 Donor statistics, row 26, 4 donors |
| A4 | COL1A1 fold, RPL13A + RNA18S | not shown | 2.0503 | 1.71 to 2.46, p = 0.0011 | 6 Donor statistics, row 27, 4 donors |
| A4 | ACTA2 fold, RPL13A + RNA18S | not shown | 2.6836 | 2.09 to 3.44, p = 0.0011 | 6 Donor statistics, row 28, 4 donors |
| A4 | COL2A1 fold, RPL13A + RNA18S, all donors | 2.2 | 1.0039 | 0.96 to 1.05, p = 0.8329 | 6 Donor statistics, row 24, 5 donors |
| A4 | ACAN fold, RPL13A + RNA18S, all donors | 2.3 | 1.0322 | 0.97 to 1.10, p = 0.2140 | 6 Donor statistics, row 25, 5 donors |
| A4 | SOX9 fold, RPL13A + RNA18S, all donors | 2.2 | 0.9919 | 0.94 to 1.04, p = 0.6683 | 6 Donor statistics, row 26, 5 donors |
| A4 | COL1A1 fold, RPL13A + RNA18S, all donors | not shown | 1.8264 | 1.29 to 2.58, p = 0.0083 | 6 Donor statistics, row 27, 5 donors |

… (20 more rows in the original file)

**Sheet: 1 Loading**

| 1  Was four weeks of compression delivered? |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Peak dish force by session (mean of four 15 min blocks, from D Log) and DL construct thickness (from D Morphometry). Yellow = assumption taken from the supplement. |   |   |   |   |   |   |   |   |   |   |
| Method: a session counts as "in contact" if its mean peak force exceeds the highest reading of a dish with no constructs (S1.3). |   |   |   |   |   |   |   |   |   |   |
| Lower platen stop (mm), S1.2 |   |   | 1.8 |   |   |   |   |   |   |   |
| Highest no-construct peak force (mN), S1.3 |   |   | 5 |   |   |   |   |   |   |   |
| Cycles per session (4 x 900) |   |   | 3600 |   |   |   |   |   |   |   |
| 1a  Mean peak dish force by session (mN) |   |   |   |   |   |   |   |   |   |   |
| Culture day | HC-07 | HC-09 | HC-12 | HC-14 | HC-11 | Highest block, 4 analysed donors | Highest block, HC-11 |   |   |   |
| 0 | 331.825 | 333.7 | 339.525 | 332.3 | 338.375 | 359.4 | 356.1 |   |   |   |
| 1 | 294.75 | 297.2 | 287.7 | 290.425 | 318.375 | 322.8 | 341.9 |   |   |   |
| 2 | 254.65 | 257.8 | 249.65 | 258.425 | 298.775 | 274.2 | 312.9 |   |   |   |
| 3 | 215.05 | 216.8 | 198.375 | 207.325 | 280.625 | 222.6 | 289.4 |   |   |   |
| 4 | 138.725 | 140.95 | 118.8 | 141.8 | 250.225 | 147.1 | 265.3 |   |   |   |
| 7 | 1.825 | 2.35 | 2.6 | 2.45 | 163.425 | 4.2 | 174.3 |   |   |   |
| 8 | 2.525 | 1.65 | 2.425 | 3.2 | 124.775 | 5 | 130 |   |   |   |
| 9 | 2.575 | 2.65 | 2.7 | 2.575 | 82.525 | 4.6 | 87.1 |   |   |   |
| 10 | 1.025 | 1.625 | 2.35 | 2.05 | 43.6 | 3.4 | 49.2 |   |   |   |
| 11 | 2.45 | 1.4 | 3.425 | 1.475 | 7 | 4.4 | 7.3 |   |   |   |
| 14 | 2.5 | 2.4 | 2.1 | 1.5 | 1.975 | 4.1 | 2.1 |   |   |   |
| 15 | 1.8 | 2.225 | 2.6 | 1.95 | 2.35 | 3.8 | 3.5 |   |   |   |
| 16 | 2.125 | 2.275 | 2.375 | 2.175 | 2.125 | 4.5 | 3.6 |   |   |   |
| 17 | 1.4 | 2.925 | 2.15 | 1.875 | 3.1 | 4.4 | 3.9 |   |   |   |
| 18 | 2.55 | 2.175 | 2.025 | 1.725 | 2.875 | 4.1 | 5 |   |   |   |
| 21 | 2.175 | 1.525 | 3.075 | 2.225 | 2.325 | 4.5 | 4.2 |   |   |   |
| 22 | 2.075 | 2.825 | 1.7 | 1.7 | 1.675 | 3.7 | 2.2 |   |   |   |
| 23 | 2.375 | 2.6 | 2 | 2.375 | 2.375 | 4.3 | 3.7 |   |   |   |
| 24 | 2.35 | 1.425 | 2.2 | 1.45 | 1.325 | 4.6 | 2 |   |   |   |
| 25 | 1.8 | 2.2 | 1.85 | 2.4 | 2.875 | 3.6 | 3.3 |   |   |   |
| Sessions in contact | 5 | 5 | 5 | 5 | 10 |   |   |   |   |   |
| Sessions run | 20 | 20 | 20 | 20 | 20 |   |   |   |   |   |
| Cycles in contact | 18000 | 18000 | 18000 | 18000 | 36000 |   |   |   |   |   |
| Cycles reported | 72000 | 72000 | 72000 | 72000 | 72000 |   |   |   |   |   |
| Share of cycles in contact | 0.25 | 0.25 | 0.25 | 0.25 | 0.5 |   |   |   |   |   |
| Last day in contact | 4 | 4 | 4 | 4 | 11 |   |   |   |   |   |
| Day 4 force / day 0 force | 0.4181 | 0.4224 | 0.3499 | 0.4267 | 0.7395 |   |   |   |   |   |
| HC-11 on day 11 reads about 7 mN: above the empty-dish ceiling but marginal. Treating it as no contact gives 9 sessions, not 10. |   |   |   |   |   |   |   |   |   |   |
| 1b  DL construct thickness (mm), mean of four constructs per donor |   |   |   |   |   |   |   |   |   |   |
| Culture day | HC-07 | HC-09 | HC-12 | HC-14 | HC-11 | Mean, 4 analysed donors | Thickest construct, 4 donors | Thickest construct, HC-11 | Strain reached, 4 donors (max(0,(h-stop)/h)) | Strain reached, HC-11 |
| 0 | 2 | 2 | 1.995 | 2 | 1.9975 | 1.9988 | 2.02 | 2.01 | 0.0994 | 0.0989 |
| 3 | 1.925 | 1.925 | 1.9175 | 1.9225 | 1.965 | 1.9225 | 1.95 | 1.97 | 0.0637 | 0.084 |
| 7 | 1.74 | 1.755 | 1.73 | 1.755 | 1.8925 | 1.745 | 1.78 | 1.9 | 0 | 0.0489 |
| 10 | 1.5725 | 1.5925 | 1.5625 | 1.5825 | 1.825 | 1.5775 | 1.61 | 1.84 | 0 | 0.0137 |
| 14 | 1.33 | 1.365 | 1.315 | 1.345 | 1.7125 | 1.3388 | 1.39 | 1.73 | 0 | 0 |
| 21 | 1.01 | 1.0625 | 0.98 | 1.025 | 1.54 | 1.0194 | 1.08 | 1.56 | 0 | 0 |
| 28 | 0.7975 | 0.87 | 0.77 | 0.83 | 1.42 | 0.8169 | 0.89 | 1.45 | 0 | 0 |
| Share of days 0-28 thinning that happened after day 7 (no contact), 4 donors |   |   |   |   |   | 0.7853 |   |   |   |   |
| Day 4 strain, from thickness interpolated between day 3 and day 7, 4 donors |   |   |   |   |   | 0.0416 |   |   |   |   |
| Two independent records agree: the force falls to the empty-dish reading at the same time as thickness falls below the platen stop. The log "status" column says COMPLETE throughout; it records actuator travel only. |   |   |   |   |   |   |   |   |   |   |

(2 charts on this sheet)

**Sheet: 2 Modulus**

| 2  Elastic modulus: half-space Hertz (manuscript) and bonded finite layer |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hertz: E = F x 3(1-v^2) / (4 R^0.5 d^1.5). Finite layer: E = E\_Hertz / f(x), x = sqrt(R d)/h, f = 1 + c1 x + c2 x^2 + c3 x^3 + c4 x^4, h = that construct's own day 28 thickness. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Main correction: Dimitriadis et al. 2002 (Biophys J 82:2798), layer bonded to rigid base, v = 0.5. Check columns use my own numerical solution of the same problem and an unbonded layer (tab 8). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   | Layer factor coefficients |   |   | c1 | c2 | c3 | c4 |   |   |   |   |
| Sphere radius R (mm) |   |   | 3 |   | Main: bonded, published |   |   | 1.133 | 1.283 | 0.769 | 0.0975 |   |   |   |   |
| Poisson ratio v |   |   | 0.5 |   | Check: numerical (tab 8) |   |   | 1.1541 | 1.1283 | 2.9444 | -1.1343 |   |   |   |   |
|   |   |   |   |   | Bound: not bonded (tab 8) |   |   | 0.7458 | 0.6061 | 0.5373 | -0.3963 |   |   |   |   |
| 2a  Group means over indentations (reproduces the manuscript, then corrects it) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Group (n = sites) |   |   | Sites | h (mm) | a/h at 80 | Depth/h | E Hertz 20 | E Hertz 40 | E Hertz 60 | E Hertz 80 | SD | E layer 20 | E layer 40 | E layer 60 | E layer 80 |
| FS, 4 analysed donors |   |   | 48 | 1.8487 | 0.2651 | 0.0433 | 16.2661 | 17.4102 | 18.4805 | 19.4114 | 2.0454 | 13.8493 | 13.7889 | 13.8195 | 13.8132 |
| DL, 4 analysed donors |   |   | 48 | 0.8169 | 0.6016 | 0.0982 | 33.6637 | 40.4258 | 46.7731 | 52.9666 | 6.7752 | 22.7493 | 22.7252 | 22.7252 | 22.719 |
| FS, HC-11 |   |   | 12 | 1.8825 | 0.2603 | 0.0425 | 17.1082 | 18.3997 | 19.497 | 20.4164 | 1.5064 | 14.6126 | 14.6413 | 14.6662 | 14.63 |
| DL, HC-11 |   |   | 12 | 1.42 | 0.3452 | 0.0564 | 14.8883 | 16.4173 | 17.7071 | 18.9094 | 1.4822 | 12.0285 | 12.0324 | 12.0083 | 11.9917 |
| DL / FS, 4 donors |   |   |   |   |   |   | 2.0696 | 2.322 | 2.5309 | 2.7286 |   | 1.6426 | 1.6481 | 1.6444 | 1.6447 |
| Manuscript test: unpaired t, 48 v 48 sites, p = |   |   |   |   |   |   |   |   |   | 0 |   |   |   |   |   |
| 2b  Reading the table |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| • If a half-space model were right, E would not change with depth. Hertz E rises with depth in both groups and most in DL, the thinner constructs (row 12, columns H to K). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| • With the bonded-layer correction E is flat with depth in both groups (columns M to P). This comes from the authors' own force records. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| • Factor f is about 2.3 in DL and 1.4 in FS, so the half-space model by itself inflates the DL/FS ratio about 1.7-fold. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| • The published series (main) is the smaller bonded correction. My numerical solution gives a larger f in thin constructs and so a smaller DL/FS ratio (column S). The unbonded case (column T) does not apply, because the constructs were glued down; it is an upper bound. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| • p values for inference are in tab 6, by donor. The p on row 16 only reproduces the manuscript. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| DL constructs (4 donors) with 80 µm deeper than 10% of thickness |   |   |   |   |   |   |   | 8 | of 16 | deepest: | 0.1096 |   |   |   |   |
| Contact radius a = sqrt(R d) at 80 µm (mm) |   |   |   |   |   |   |   | 0.4899 |   |   |   |   |   |   |   |
| 2c  All 120 indentations |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Construct | Donor | Group | Site | F 20 µm (mN) | F 40 µm | F 60 µm | F 80 µm | h day 28 (mm) | a/h at 80 µm | Depth / h | E Hertz 20 (kPa) | E Hertz 40 | E Hertz 60 | E Hertz 80 | E layer 20 (kPa) |
| HC-11-FS-1 | HC-11 | FS | centre | 0.167 | 0.502 | 0.976 | 1.569 | 1.91 | 0.2565 | 0.0419 | 19.1749 | 20.3787 | 21.5668 | 22.519 | 16.4161 |
| HC-11-FS-1 | HC-11 | FS | +1 mm | 0.158 | 0.49 | 0.952 | 1.536 | 1.91 | 0.2565 | 0.0419 | 18.1415 | 19.8915 | 21.0364 | 22.0454 | 15.5314 |
| HC-11-FS-1 | HC-11 | FS | -1 mm | 0.15 | 0.462 | 0.894 | 1.438 | 1.91 | 0.2565 | 0.0419 | 17.223 | 18.7549 | 19.7548 | 20.6389 | 14.745 |
| HC-11-FS-2 | HC-11 | FS | centre | 0.163 | 0.504 | 0.977 | 1.571 | 1.88 | 0.2606 | 0.0426 | 18.7156 | 20.4599 | 21.5889 | 22.5477 | 15.9808 |
| HC-11-FS-2 | HC-11 | FS | +1 mm | 0.153 | 0.462 | 0.903 | 1.454 | 1.88 | 0.2606 | 0.0426 | 17.5674 | 18.7549 | 19.9537 | 20.8685 | 15.0004 |
| HC-11-FS-2 | HC-11 | FS | -1 mm | 0.147 | 0.462 | 0.903 | 1.455 | 1.88 | 0.2606 | 0.0426 | 16.8785 | 18.7549 | 19.9537 | 20.8829 | 14.4122 |
| HC-11-FS-3 | HC-11 | FS | centre | 0.143 | 0.418 | 0.827 | 1.329 | 1.89 | 0.2592 | 0.0423 | 16.4192 | 16.9687 | 18.2743 | 19.0744 | 14.0324 |
| HC-11-FS-3 | HC-11 | FS | +1 mm | 0.145 | 0.433 | 0.843 | 1.355 | 1.89 | 0.2592 | 0.0423 | 16.6489 | 17.5776 | 18.6278 | 19.4476 | 14.2287 |
| HC-11-FS-3 | HC-11 | FS | -1 mm | 0.154 | 0.462 | 0.894 | 1.449 | 1.89 | 0.2592 | 0.0423 | 17.6823 | 18.7549 | 19.7548 | 20.7967 | 15.1119 |
| HC-11-FS-4 | HC-11 | FS | centre | 0.131 | 0.403 | 0.785 | 1.267 | 1.85 | 0.2648 | 0.0432 | 15.0414 | 16.3598 | 17.3462 | 18.1846 | 12.8086 |
| HC-11-FS-4 | HC-11 | FS | +1 mm | 0.142 | 0.434 | 0.846 | 1.372 | 1.85 | 0.2648 | 0.0432 | 16.3044 | 17.6182 | 18.6941 | 19.6916 | 13.8841 |
| HC-11-FS-4 | HC-11 | FS | -1 mm | 0.135 | 0.407 | 0.788 | 1.275 | 1.85 | 0.2648 | 0.0432 | 15.5007 | 16.5221 | 17.4125 | 18.2994 | 13.1997 |
| HC-07-FS-1 | HC-07 | FS | centre | 0.145 | 0.448 | 0.868 | 1.406 | 1.83 | 0.2677 | 0.0437 | 16.6489 | 18.1865 | 19.1803 | 20.1796 | 14.151 |
| HC-07-FS-1 | HC-07 | FS | +1 mm | 0.134 | 0.405 | 0.793 | 1.29 | 1.83 | 0.2677 | 0.0437 | 15.3859 | 16.441 | 17.523 | 18.5147 | 13.0775 |
| HC-07-FS-1 | HC-07 | FS | -1 mm | 0.145 | 0.432 | 0.845 | 1.36 | 1.83 | 0.2677 | 0.0437 | 16.6489 | 17.537 | 18.672 | 19.5194 | 14.151 |
| HC-07-FS-2 | HC-07 | FS | centre | 0.139 | 0.424 | 0.828 | 1.342 | 1.85 | 0.2648 | 0.0432 | 15.96 | 17.2123 | 18.2964 | 19.261 | 13.5908 |
| HC-07-FS-2 | HC-07 | FS | +1 mm | 0.143 | 0.414 | 0.802 | 1.294 | 1.85 | 0.2648 | 0.0432 | 16.4192 | 16.8063 | 17.7219 | 18.5721 | 13.9819 |
| HC-07-FS-2 | HC-07 | FS | -1 mm | 0.152 | 0.45 | 0.875 | 1.418 | 1.85 | 0.2648 | 0.0432 | 17.4526 | 18.2677 | 19.335 | 20.3518 | 14.8619 |
| HC-07-FS-3 | HC-07 | FS | centre | 0.156 | 0.468 | 0.911 | 1.474 | 1.88 | 0.2606 | 0.0426 | 17.9119 | 18.9984 | 20.1304 | 21.1556 | 15.2945 |
| HC-07-FS-3 | HC-07 | FS | +1 mm | 0.15 | 0.442 | 0.863 | 1.397 | 1.88 | 0.2606 | 0.0426 | 17.223 | 17.943 | 19.0698 | 20.0504 | 14.7063 |
| HC-07-FS-3 | HC-07 | FS | -1 mm | 0.14 | 0.434 | 0.835 | 1.348 | 1.88 | 0.2606 | 0.0426 | 16.0748 | 17.6182 | 18.4511 | 19.3471 | 13.7259 |
| HC-07-FS-4 | HC-07 | FS | centre | 0.123 | 0.378 | 0.741 | 1.195 | 1.88 | 0.2606 | 0.0426 | 14.1228 | 15.3449 | 16.3739 | 17.1512 | 12.0592 |
| HC-07-FS-4 | HC-07 | FS | +1 mm | 0.118 | 0.355 | 0.696 | 1.128 | 1.88 | 0.2606 | 0.0426 | 13.5487 | 14.4112 | 15.3796 | 16.1896 | 11.5689 |
| HC-07-FS-4 | HC-07 | FS | -1 mm | 0.126 | 0.391 | 0.757 | 1.226 | 1.88 | 0.2606 | 0.0426 | 14.4673 | 15.8726 | 16.7275 | 17.5961 | 12.3533 |
| HC-09-FS-1 | HC-09 | FS | centre | 0.152 | 0.469 | 0.92 | 1.486 | 1.81 | 0.2707 | 0.0442 | 17.4526 | 19.039 | 20.3293 | 21.3278 | 14.8058 |
| HC-09-FS-1 | HC-09 | FS | +1 mm | 0.149 | 0.457 | 0.887 | 1.431 | 1.81 | 0.2707 | 0.0442 | 17.1082 | 18.5519 | 19.6001 | 20.5384 | 14.5136 |
| HC-09-FS-1 | HC-09 | FS | -1 mm | 0.163 | 0.498 | 0.967 | 1.563 | 1.81 | 0.2707 | 0.0442 | 18.7156 | 20.2163 | 21.3679 | 22.4329 | 15.8773 |
| HC-09-FS-2 | HC-09 | FS | centre | 0.168 | 0.511 | 1.001 | 1.615 | 1.85 | 0.2648 | 0.0432 | 19.2897 | 20.744 | 22.1192 | 23.1793 | 16.4263 |
| HC-09-FS-2 | HC-09 | FS | +1 mm | 0.169 | 0.514 | 0.993 | 1.616 | 1.85 | 0.2648 | 0.0432 | 19.4046 | 20.8658 | 21.9424 | 23.1936 | 16.524 |
| HC-09-FS-2 | HC-09 | FS | -1 mm | 0.156 | 0.473 | 0.924 | 1.493 | 1.85 | 0.2648 | 0.0432 | 17.9119 | 19.2014 | 20.4177 | 21.4283 | 15.253 |
| HC-09-FS-3 | HC-09 | FS | centre | 0.17 | 0.517 | 1.024 | 1.65 | 1.83 | 0.2677 | 0.0437 | 19.5194 | 20.9876 | 22.6274 | 23.6816 | 16.5908 |
| HC-09-FS-3 | HC-09 | FS | +1 mm | 0.156 | 0.479 | 0.927 | 1.515 | 1.83 | 0.2677 | 0.0437 | 17.9119 | 19.445 | 20.484 | 21.744 | 15.2245 |
| HC-09-FS-3 | HC-09 | FS | -1 mm | 0.162 | 0.494 | 0.97 | 1.56 | 1.83 | 0.2677 | 0.0437 | 18.6008 | 20.0539 | 21.4342 | 22.3899 | 15.8101 |
| HC-09-FS-4 | HC-09 | FS | centre | 0.141 | 0.426 | 0.83 | 1.345 | 1.86 | 0.2634 | 0.043 | 16.1896 | 17.2934 | 18.3406 | 19.3041 | 13.799 |
| HC-09-FS-4 | HC-09 | FS | +1 mm | 0.148 | 0.44 | 0.864 | 1.399 | 1.86 | 0.2634 | 0.043 | 16.9933 | 17.8618 | 19.0919 | 20.0791 | 14.484 |

… (85 more rows and more columns in the original file)

**Sheet: 3 Constructs**

| 3  Construct composition, day 28 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per construct. sGAG and DNA per construct = digest concentration x digest volume (1.0 mL). Hydrated volume = pi/4 x diameter^2 x thickness. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Manuscript reports sGAG per wet weight only. The wet weight of DL constructs fell by more than half. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3a  Group summary |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Group |   | n | Wet wt (mg) | Dry wt (mg) | sGAG (µg each) | DNA (µg each) | sGAG / wet wt (µg/mg) | sGAG / DNA (µg/µg) | sGAG / dry wt (µg/mg) | Dry / wet | h (mm) | Diameter (mm) | Volume (mm3) | E Hertz (kPa) | E layer (kPa) |
| FS, 4 donors mean |   | 16 | 50.6313 | 5.5762 | 206.281 | 6.5056 | 4.0747 | 31.7546 | 37.0799 | 0.1103 | 1.8487 | 5.8125 | 49.0621 | 19.4114 | 13.8132 |
| FS, 4 donors SD |   | 16 | 1.779 | 0.1948 | 19.9149 | 0.4542 | 0.3746 | 2.7582 | 4.2295 | 0.0057 | 0.0296 | 0.0409 | 1.2147 | 1.9571 | 1.3877 |
| DL, 4 donors mean |   | 16 | 20.8 | 5.46 | 204.15 | 6.4713 | 9.8746 | 31.5632 | 37.4149 | 0.2636 | 0.8169 | 5.5994 | 20.129 | 52.9666 | 22.719 |
| DL, 4 donors SD |   | 16 | 1.3957 | 0.1089 | 19.8745 | 0.4319 | 1.2908 | 2.475 | 3.8223 | 0.0187 | 0.047 | 0.0579 | 1.4217 | 6.6242 | 2.3582 |
| DL / FS |   |   | 0.4108 | 0.9792 | 0.9897 | 0.9947 | 2.4234 | 0.994 | 1.009 | 2.3906 | 0.4419 | 0.9633 | 0.4103 | 2.7286 | 1.6447 |
| FS, HC-11 mean |   | 4 | 51.925 | 5.6975 | 221.275 | 6.905 | 4.2639 | 32.073 | 38.8612 | 0.1097 | 1.8825 | 5.85 | 50.5955 | 20.4164 | 14.63 |
| DL, HC-11 mean |   | 4 | 38 | 5.37 | 214.65 | 6.905 | 5.6634 | 31.1041 | 40.0195 | 0.1415 | 1.42 | 5.76 | 37.0105 | 18.9094 | 11.9917 |
| DL / FS, HC-11 |   |   | 0.7318 | 0.9425 | 0.9701 | 1 | 1.3282 | 0.9698 | 1.0298 | 1.2894 | 0.7543 | 0.9846 | 0.7315 | 0.9262 | 0.8197 |
| Manuscript tests (unpaired t, 16 v 16) |   |   |   |   |   | 0.8278 | 0 |   |   |   |   |   |   |   |   |
| Check: sGAG/wet wt ratio = (sGAG per construct ratio) / (wet weight ratio) |   |   |   |   |   |   | 2.409 | so the whole 2.4-fold rise comes from the denominator (construct shrinkage). |   |   |   |   |   |   |   |
| 3b  All 40 constructs (analysed donors are rows 27 to 58; HC-11 sits outside them) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Construct | Donor | Group | Wet wt (mg) | Dry wt (mg) | sGAG (µg each) | DNA (µg each) | sGAG / wet wt (µg/mg) | sGAG / DNA (µg/µg) | sGAG / dry wt (µg/mg) | Dry / wet | h (mm) | Diameter (mm) | Volume (mm3) | E Hertz (kPa) | E layer (kPa) |
| HC-11-FS-1 | HC-11 | FS | 52.9 | 5.73 | 232.4 | 6.73 | 4.3932 | 34.5319 | 40.5585 | 0.1083 | 1.91 | 5.85 | 51.3375 | 21.7344 | 15.6542 |
| HC-11-FS-2 | HC-11 | FS | 51.1 | 5.7 | 208.3 | 6.53 | 4.0763 | 31.8989 | 36.5439 | 0.1115 | 1.88 | 5.82 | 50.0142 | 21.433 | 15.3486 |
| HC-11-FS-3 | HC-11 | FS | 50.6 | 5.57 | 233 | 7.3 | 4.6047 | 31.9178 | 41.8312 | 0.1101 | 1.89 | 5.82 | 50.2803 | 19.7729 | 14.1872 |
| HC-11-FS-4 | HC-11 | FS | 53.1 | 5.79 | 211.4 | 7.06 | 3.9812 | 29.9433 | 36.5112 | 0.109 | 1.85 | 5.91 | 50.7501 | 18.7252 | 13.3298 |
| HC-07-FS-1 | HC-07 | FS | 50.8 | 5.58 | 229.8 | 6.75 | 4.5236 | 34.0444 | 41.1828 | 0.1098 | 1.83 | 5.83 | 48.8515 | 19.4046 | 13.7571 |
| HC-07-FS-2 | HC-07 | FS | 49.8 | 5.84 | 203.7 | 6.26 | 4.0904 | 32.5399 | 34.8801 | 0.1173 | 1.85 | 5.76 | 48.2066 | 19.395 | 13.8066 |
| HC-07-FS-3 | HC-07 | FS | 51.8 | 5.55 | 203.5 | 6.42 | 3.9286 | 31.6978 | 36.6667 | 0.1071 | 1.88 | 5.85 | 50.5312 | 20.1844 | 14.4544 |
| HC-07-FS-4 | HC-07 | FS | 51.3 | 5.91 | 204.2 | 6.99 | 3.9805 | 29.2132 | 34.5516 | 0.1152 | 1.88 | 5.84 | 50.3586 | 16.979 | 12.1589 |
| HC-09-FS-1 | HC-09 | FS | 49.6 | 5.27 | 203.2 | 5.7 | 4.0968 | 35.6491 | 38.5579 | 0.1062 | 1.81 | 5.81 | 47.9867 | 21.433 | 15.1318 |
| HC-09-FS-2 | HC-09 | FS | 52.2 | 5.59 | 189.4 | 6.43 | 3.6284 | 29.4557 | 33.8819 | 0.1071 | 1.85 | 5.84 | 49.555 | 22.6004 | 16.0884 |
| HC-09-FS-3 | HC-09 | FS | 48.4 | 5.71 | 184.4 | 6.11 | 3.8099 | 30.18 | 32.2942 | 0.118 | 1.83 | 5.75 | 47.52 | 22.6052 | 16.0262 |
| HC-09-FS-4 | HC-09 | FS | 51.4 | 5.8 | 176 | 6.18 | 3.4241 | 28.479 | 30.3448 | 0.1128 | 1.86 | 5.8 | 49.1427 | 19.2419 | 13.7252 |
| HC-12-FS-1 | HC-12 | FS | 49.4 | 5.69 | 183.1 | 6.38 | 3.7065 | 28.6991 | 32.1793 | 0.1152 | 1.84 | 5.77 | 48.1127 | 17.5674 | 12.4803 |
| HC-12-FS-2 | HC-12 | FS | 48.4 | 5.6 | 190.2 | 6.71 | 3.9298 | 28.3458 | 33.9643 | 0.1157 | 1.86 | 5.76 | 48.4672 | 18.3951 | 13.1212 |
| HC-12-FS-3 | HC-12 | FS | 50.9 | 5.27 | 209.2 | 6.18 | 4.11 | 33.8511 | 39.6964 | 0.1035 | 1.83 | 5.85 | 49.1873 | 15.7064 | 11.1353 |
| HC-12-FS-4 | HC-12 | FS | 48.9 | 5.46 | 202.5 | 5.96 | 4.1411 | 33.9765 | 37.0879 | 0.1117 | 1.79 | 5.78 | 46.9676 | 18.4621 | 12.9786 |
| HC-14-FS-1 | HC-14 | FS | 53.7 | 5.26 | 229.1 | 6.93 | 4.2663 | 33.0592 | 43.5551 | 0.098 | 1.88 | 5.87 | 50.8773 | 18.5338 | 13.2724 |
| HC-14-FS-2 | HC-14 | FS | 54.2 | 5.61 | 236.4 | 7.31 | 4.3616 | 32.3393 | 42.139 | 0.1035 | 1.9 | 5.86 | 51.2435 | 18.7635 | 13.4888 |
| HC-14-FS-3 | HC-14 | FS | 50.7 | 5.56 | 212 | 7.23 | 4.1815 | 29.3223 | 38.1295 | 0.1097 | 1.82 | 5.85 | 48.9185 | 19.4093 | 13.7319 |
| HC-14-FS-4 | HC-14 | FS | 48.6 | 5.52 | 243.8 | 6.55 | 5.0165 | 37.2214 | 44.1667 | 0.1136 | 1.87 | 5.78 | 49.0667 | 21.9019 | 15.6536 |
| HC-07-DL-1 | HC-07 | DL | 21.7 | 5.35 | 214.6 | 6.33 | 9.8894 | 33.9021 | 40.1121 | 0.2465 | 0.84 | 5.57 | 20.4682 | 58.5485 | 25.895 |
| HC-07-DL-2 | HC-07 | DL | 19.8 | 5.38 | 220 | 6.88 | 11.1111 | 31.9767 | 40.8922 | 0.2717 | 0.78 | 5.61 | 19.2801 | 68.8823 | 28.4236 |
| HC-07-DL-3 | HC-07 | DL | 19.8 | 5.62 | 197 | 6.46 | 9.9495 | 30.4954 | 35.0534 | 0.2838 | 0.78 | 5.53 | 18.7342 | 58.3476 | 24.0765 |
| HC-07-DL-4 | HC-07 | DL | 20.7 | 5.5 | 226.4 | 7.03 | 10.9372 | 32.2048 | 41.1636 | 0.2657 | 0.79 | 5.61 | 19.5273 | 58.6394 | 24.4965 |
| HC-09-DL-1 | HC-09 | DL | 22.5 | 5.58 | 163.5 | 6.12 | 7.2667 | 26.7157 | 29.3011 | 0.248 | 0.89 | 5.6 | 21.9208 | 41.8088 | 19.4495 |
| HC-09-DL-2 | HC-09 | DL | 22.9 | 5.42 | 181.4 | 6.28 | 7.9214 | 28.8854 | 33.4686 | 0.2367 | 0.89 | 5.67 | 22.4722 | 48.5209 | 22.5721 |
| HC-09-DL-3 | HC-09 | DL | 22.7 | 5.49 | 186.9 | 5.94 | 8.2335 | 31.4646 | 34.0437 | 0.2419 | 0.88 | 5.68 | 22.2982 | 49.8175 | 22.953 |
| HC-09-DL-4 | HC-09 | DL | 21.1 | 5.4 | 183.5 | 5.59 | 8.6967 | 32.8265 | 33.9815 | 0.2559 | 0.82 | 5.69 | 20.8511 | 49.8318 | 21.5606 |
| HC-12-DL-1 | HC-12 | DL | 18.5 | 5.46 | 208.1 | 6.16 | 11.2486 | 33.7825 | 38.1136 | 0.2951 | 0.73 | 5.57 | 17.7878 | 56.7162 | 21.8951 |
| HC-12-DL-2 | HC-12 | DL | 19.8 | 5.47 | 210 | 6.15 | 10.6061 | 34.1463 | 38.3912 | 0.2763 | 0.79 | 5.53 | 18.9744 | 49.8031 | 20.8052 |
| HC-12-DL-3 | HC-12 | DL | 19.6 | 5.53 | 205.8 | 6.74 | 10.5 | 30.5341 | 37.2152 | 0.2821 | 0.79 | 5.57 | 19.2499 | 48.5831 | 20.2955 |
| HC-12-DL-4 | HC-12 | DL | 18.7 | 5.43 | 184.7 | 6.68 | 9.877 | 27.6497 | 34.0147 | 0.2904 | 0.77 | 5.49 | 18.2274 | 59.0222 | 24.0493 |
| HC-14-DL-1 | HC-14 | DL | 19.9 | 5.38 | 239 | 6.95 | 12.0101 | 34.3885 | 44.4238 | 0.2704 | 0.79 | 5.62 | 19.597 | 47.4732 | 19.8319 |
| HC-14-DL-2 | HC-14 | DL | 21.6 | 5.41 | 211.3 | 7.17 | 9.7824 | 29.47 | 39.0573 | 0.2505 | 0.86 | 5.56 | 20.8804 | 49.65 | 22.4238 |
| HC-14-DL-3 | HC-14 | DL | 21.7 | 5.69 | 223.9 | 6.39 | 10.318 | 35.0391 | 39.3497 | 0.2622 | 0.84 | 5.64 | 20.9859 | 47.8272 | 21.1531 |
| HC-14-DL-4 | HC-14 | DL | 21.8 | 5.25 | 210.3 | 6.67 | 9.6468 | 31.5292 | 40.0571 | 0.2408 | 0.83 | 5.65 | 20.8097 | 53.994 | 23.6228 |
| HC-11-DL-1 | HC-11 | DL | 39.5 | 5.62 | 205.1 | 7.1 | 5.1924 | 28.8873 | 36.4947 | 0.1423 | 1.45 | 5.8 | 38.3102 | 20.5623 | 13.1795 |
| HC-11-DL-2 | HC-11 | DL | 39.1 | 5.11 | 204.4 | 6.57 | 5.2276 | 31.1111 | 40 | 0.1307 | 1.43 | 5.79 | 37.6516 | 18.3042 | 11.6514 |
| HC-11-DL-3 | HC-11 | DL | 37.4 | 5.33 | 232.3 | 7.29 | 6.2112 | 31.8656 | 43.5835 | 0.1425 | 1.43 | 5.73 | 36.8753 | 17.2612 | 10.9875 |
| HC-11-DL-4 | HC-11 | DL | 36 | 5.42 | 216.8 | 6.66 | 6.0222 | 32.5526 | 40 | 0.1506 | 1.37 | 5.72 | 35.2049 | 19.5098 | 12.1483 |

… (more columns in the original file)

**Sheet: 4 Medium sGAG**

| 4  sGAG released to medium, days 0 to 28 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Released = volume recovered x concentration, summed over eight collections, divided by six constructs per dish. Retained = tab 3 mean per donor (four constructs). |   |   |   |   |   |   |   |   |   |   |   |   |
| Deposited by the authors; not mentioned in the Results. Release before day 0 (three days of pre-culture) is not in the deposit. Assumes the two RNA constructs in each dish release like the other four. |   |   |   |   |   |   |   |   |   |   |   |   |
| 4a  Balance per construct (µg) |   |   |   |   |   |   |   |   |   |   |   |   |
| Donor | Released FS | Released DL | DL/FS | Retained FS | Retained DL | DL/FS | Total FS | Total DL | DL/FS | Share retained FS | Share retained DL | Excess DL release after day 7 |
| HC-07 | 58 | 134.986 | 2.3274 | 210.3 | 214.5 | 1.02 | 268.3 | 349.486 | 1.3026 | 0.7838 | 0.6138 | 0.9217 |
| HC-09 | 65.9828 | 127.989 | 1.9397 | 188.25 | 178.825 | 0.9499 | 254.233 | 306.814 | 1.2068 | 0.7405 | 0.5828 | 0.9383 |
| HC-12 | 54.0175 | 141.027 | 2.6108 | 196.25 | 202.15 | 1.0301 | 250.268 | 343.177 | 1.3712 | 0.7842 | 0.5891 | 0.9094 |
| HC-14 | 69.9885 | 138.988 | 1.9859 | 230.325 | 221.125 | 0.9601 | 300.313 | 360.113 | 1.1991 | 0.7669 | 0.614 | 0.9406 |
| HC-11 | 60.9715 | 103.987 | 1.7055 | 221.275 | 214.65 | 0.9701 | 282.247 | 318.637 | 1.1289 | 0.784 | 0.6737 | 0.9678 |
| Mean, 4 donors | 61.9972 | 135.748 | 2.2159 | 206.281 | 204.15 | 0.99 | 268.279 | 339.898 | 1.2699 | 0.7688 | 0.5999 | 0.9275 |
| Mean, 5 donors | 61.7921 | 129.395 | 2.1138 | 209.28 | 206.25 | 0.986 | 271.072 | 335.646 | 1.2417 | 0.7719 | 0.6147 | 0.9356 |
| Extra sGAG made per DL construct (total DL - FS), 4 donors, µg |   |   |   |   |   |   | 71.6192 | of which in medium |   | 73.7504 |   |   |
| All of the extra sGAG in DL cultures was found in the medium. Most of it appeared after day 7, when the platen was no longer touching the analysed constructs. |   |   |   |   |   |   |   |   |   |   |   |   |
| 4b  Every medium change |   |   |   |   |   |   |   |   |   |   |   |   |
| Donor | Group | Collection day | Volume (mL) | sGAG (µg/mL) | sGAG (µg/dish) |   |   |   |   |   |   |   |
| HC-07 | FS | 3 | 17.3 | 1.93 | 33.389 |   |   |   |   |   |   |   |
| HC-07 | FS | 7 | 17.8 | 2.61 | 46.458 |   |   |   |   |   |   |   |
| HC-07 | FS | 10 | 17.1 | 2.31 | 39.501 |   |   |   |   |   |   |   |
| HC-07 | FS | 14 | 17.3 | 2.79 | 48.267 |   |   |   |   |   |   |   |
| HC-07 | FS | 17 | 17.8 | 2.57 | 45.746 |   |   |   |   |   |   |   |
| HC-07 | FS | 21 | 17.2 | 2.56 | 44.032 |   |   |   |   |   |   |   |
| HC-07 | FS | 24 | 17.7 | 2.41 | 42.657 |   |   |   |   |   |   |   |
| HC-07 | FS | 28 | 17.5 | 2.74 | 47.95 |   |   |   |   |   |   |   |
| HC-07 | DL | 3 | 17.8 | 2.67 | 47.526 |   |   |   |   |   |   |   |
| HC-07 | DL | 7 | 17.7 | 3.87 | 68.499 |   |   |   |   |   |   |   |
| HC-07 | DL | 10 | 17.6 | 4.75 | 83.6 |   |   |   |   |   |   |   |
| HC-07 | DL | 14 | 17.5 | 6.19 | 108.325 |   |   |   |   |   |   |   |
| HC-07 | DL | 17 | 17.4 | 6.99 | 121.626 |   |   |   |   |   |   |   |
| HC-07 | DL | 21 | 17.2 | 7.49 | 128.828 |   |   |   |   |   |   |   |
| HC-07 | DL | 24 | 17.3 | 7.12 | 123.176 |   |   |   |   |   |   |   |
| HC-07 | DL | 28 | 17.8 | 7.21 | 128.338 |   |   |   |   |   |   |   |
| HC-09 | FS | 3 | 17.3 | 2.38 | 41.174 |   |   |   |   |   |   |   |
| HC-09 | FS | 7 | 17.7 | 2.75 | 48.675 |   |   |   |   |   |   |   |
| HC-09 | FS | 10 | 17.9 | 2.43 | 43.497 |   |   |   |   |   |   |   |
| HC-09 | FS | 14 | 17.8 | 3.05 | 54.29 |   |   |   |   |   |   |   |
| HC-09 | FS | 17 | 17.3 | 2.84 | 49.132 |   |   |   |   |   |   |   |
| HC-09 | FS | 21 | 17.7 | 3.5 | 61.95 |   |   |   |   |   |   |   |
| HC-09 | FS | 24 | 17.7 | 2.61 | 46.197 |   |   |   |   |   |   |   |
| HC-09 | FS | 28 | 17.4 | 2.93 | 50.982 |   |   |   |   |   |   |   |
| HC-09 | DL | 3 | 17.4 | 2.47 | 42.978 |   |   |   |   |   |   |   |
| HC-09 | DL | 7 | 17.5 | 3.99 | 69.825 |   |   |   |   |   |   |   |
| HC-09 | DL | 10 | 17.6 | 4.25 | 74.8 |   |   |   |   |   |   |   |
| HC-09 | DL | 14 | 17.2 | 5.9 | 101.48 |   |   |   |   |   |   |   |
| HC-09 | DL | 17 | 17.2 | 6.65 | 114.38 |   |   |   |   |   |   |   |
| HC-09 | DL | 21 | 17.7 | 6.82 | 120.714 |   |   |   |   |   |   |   |
| HC-09 | DL | 24 | 17.3 | 6.14 | 106.222 |   |   |   |   |   |   |   |
| HC-09 | DL | 28 | 17.3 | 7.95 | 137.535 |   |   |   |   |   |   |   |
| HC-11 | FS | 3 | 17.3 | 2.17 | 37.541 |   |   |   |   |   |   |   |
| HC-11 | FS | 7 | 17.7 | 2.71 | 47.967 |   |   |   |   |   |   |   |
| HC-11 | FS | 10 | 17.5 | 2.2 | 38.5 |   |   |   |   |   |   |   |
| HC-11 | FS | 14 | 17.3 | 2.86 | 49.478 |   |   |   |   |   |   |   |
| HC-11 | FS | 17 | 17.5 | 2.38 | 41.65 |   |   |   |   |   |   |   |
| HC-11 | FS | 21 | 17.5 | 2.96 | 51.8 |   |   |   |   |   |   |   |
| HC-11 | FS | 24 | 17.5 | 2.35 | 41.125 |   |   |   |   |   |   |   |
| HC-11 | FS | 28 | 17.4 | 3.32 | 57.768 |   |   |   |   |   |   |   |
| HC-11 | DL | 3 | 17.4 | 2.17 | 37.758 |   |   |   |   |   |   |   |
| HC-11 | DL | 7 | 17.8 | 3.15 | 56.07 |   |   |   |   |   |   |   |
| HC-11 | DL | 10 | 17.8 | 3.54 | 63.012 |   |   |   |   |   |   |   |
| HC-11 | DL | 14 | 17.5 | 4.91 | 85.925 |   |   |   |   |   |   |   |

… (36 more rows in the original file)

**Sheet: 5 Genes**

| 5  Gene expression: is GAPDH a valid reference? |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Ct values are the mean of three technical wells (one pooled RNA sample per donor and group, so n = donors). Fold = 2^-(dCt target - dCt reference), where dCt = Ct(DL) - Ct(FS). |   |   |   |   |   |   |   |   |   |
| RNA input was the same in every reaction (500 ng), so a stable reference should show dCt near zero. |   |   |   |   |   |   |   |   |   |
| 5a  Ct shift, DL minus FS (cycles) |   |   |   |   |   |   |   |   |   |
| Donor | COL2A1 | ACAN | SOX9 | COL1A1 | ACTA2 | GAPDH | RPL13A | RNA18S | Mean of RPL13A and RNA18S |
| HC-07 | -0.06 | -0.1233 | 0.0467 | -1.15 | -1.5533 | 1.2 | -0.0267 | 0.0267 | -0 |
| HC-09 | 0.0767 | -0.02 | -0.0567 | -0.8467 | -1.1433 | 1.05 | 0.04 | -0.0367 | 0.0017 |
| HC-12 | -0.0467 | -0.1 | 0.08 | -1.2 | -1.65 | 1.2533 | 0.02 | -0.02 | 0 |
| HC-14 | 0.0233 | -0.04 | 0.0167 | -0.95 | -1.3533 | 1.0967 | -0.01 | 0 | -0.005 |
| HC-11 | -0.0233 | 0.0533 | -0.03 | -0.2 | -0.15 | 0.85 | -0.02 | 0.0233 | 0.0017 |
| Mean, 4 donors | -0.0017 | -0.0708 | 0.0217 | -1.0367 | -1.425 | 1.15 | 0.0058 | -0.0075 | -0.0008 |
| Mean, 5 donors | -0.006 | -0.046 | 0.0113 | -0.8693 | -1.17 | 1.09 | 0.0007 | -0.0013 | -0.0003 |
| Largest absolute shift, 4 donors | 0.0767 | 0.1233 | 0.08 | 1.2 | 1.65 | 1.2533 | 0.04 | 0.0367 |   |
| GAPDH Ct rises by about one cycle in every DL sample: GAPDH transcript roughly halves. RPL13A and RNA18S do not move. |   |   |   |   |   |   |   |   |   |
| 5b  Fold change normalised to GAPDH (manuscript method) |   |   |   |   |   |   |   |   |   |
| Donor | COL2A1 | ACAN | SOX9 | COL1A1 | ACTA2 | GAPDH | COL1A1 / COL2A1 |   |   |
| HC-07 | 2.395 | 2.5024 | 2.2243 | 5.0982 | 6.7427 | 1 | 2.1287 |   |   |
| HC-09 | 1.9634 | 2.0994 | 2.1535 | 3.7235 | 4.5736 | 1 | 1.8965 |   |   |
| HC-12 | 2.4623 | 2.555 | 2.2553 | 5.4768 | 7.4815 | 1 | 2.2243 |   |   |
| HC-14 | 2.1043 | 2.1987 | 2.114 | 4.1315 | 5.4642 | 1 | 1.9634 |   |   |
| HC-11 | 1.8319 | 1.7371 | 1.8404 | 2.0705 | 2 | 1 | 1.1303 |   |   |
| Geometric mean, 4 donors | 2.2217 | 2.3308 | 2.1861 | 4.5525 | 5.9587 | 1 | 2.0491 |   |   |
| Geometric mean, 5 donors | 2.1376 | 2.1977 | 2.1121 | 3.8888 | 4.7899 | 1 | 1.8192 |   |   |
| 5c  Fold change normalised to the mean of RPL13A and RNA18S |   |   |   |   |   |   |   |   |   |
| Donor | COL2A1 | ACAN | SOX9 | COL1A1 | ACTA2 | GAPDH | COL1A1 / COL2A1 |   |   |
| HC-07 | 1.0425 | 1.0892 | 0.9682 | 2.2191 | 2.9349 | 0.4353 | 2.1287 |   |   |
| HC-09 | 0.9493 | 1.0151 | 1.0413 | 1.8004 | 2.2115 | 0.4835 | 1.8965 |   |   |
| HC-12 | 1.0329 | 1.0718 | 0.9461 | 2.2974 | 3.1383 | 0.4195 | 2.2243 |   |   |
| HC-14 | 0.9806 | 1.0246 | 0.9851 | 1.9252 | 2.5462 | 0.466 | 1.9634 |   |   |
| HC-11 | 1.0175 | 0.9648 | 1.0222 | 1.15 | 1.1109 | 0.5554 | 1.1303 |   |   |
| Geometric mean, 4 donors | 1.0006 | 1.0497 | 0.9845 | 2.0503 | 2.6836 | 0.4504 | 2.0491 |   |   |
| Geometric mean, 5 donors | 1.0039 | 1.0322 | 0.9919 | 1.8264 | 2.2496 | 0.4697 | 1.8192 |   |   |
| The COL1A1 / COL2A1 ratio (column H) is the same in 5b and 5c because the reference gene cancels. |   |   |   |   |   |   |   |   |   |
| 5d  Well-level values as in the manuscript (n = 12 wells, mean and SD of 2^-ddCt to GAPDH) |   |   |   |   |   |   |   |   |   |
| Donor, well | COL2A1 | ACAN | SOX9 |   |   |   |   |   |   |
| HC-07, well 1 | 2.5728 | 2.6882 | 2.395 |   |   |   |   |   |   |
| HC-07, well 2 | 2.434 | 2.4737 | 2.2191 |   |   |   |   |   |   |
| HC-07, well 3 | 2.1936 | 2.3565 | 2.0705 |   |   |   |   |   |   |
| HC-09, well 1 | 2.0515 | 2.0994 | 2.2294 |   |   |   |   |   |   |
| HC-09, well 2 | 1.9009 | 2.2346 | 2.2763 |   |   |   |   |   |   |
| HC-09, well 3 | 1.9408 | 1.9725 | 1.9679 |   |   |   |   |   |   |
| HC-12, well 1 | 2.4967 | 2.6147 | 2.3027 |   |   |   |   |   |   |
| HC-12, well 2 | 2.2815 | 2.3894 | 2.1189 |   |   |   |   |   |   |
| HC-12, well 3 | 2.6208 | 2.6697 | 2.3511 |   |   |   |   |   |   |
| HC-14, well 1 | 2.0801 | 2.1735 | 2.0093 |   |   |   |   |   |   |
| HC-14, well 2 | 2.1685 | 2.2501 | 2.2449 |   |   |   |   |   |   |
| HC-14, well 3 | 2.0658 | 2.1735 | 2.0946 |   |   |   |   |   |   |
| Mean | 2.2339 | 2.3413 | 2.19 |   |   |   |   |   |   |
| SD | 0.2456 | 0.2323 | 0.1362 |   |   |   |   |   |   |

**Sheet: 6 Donor statistics**

| 6  DL/FS ratios with the donor as the unit |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each donor gives one ratio (mean of its DL constructs / mean of its FS constructs). Paired t-test and 95% CI on ln(ratio), back-transformed. n = donors = dishes. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Four donors = the authors' set. Five donors = all cultured; HC-11 was left out because its modulus did not rise. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Outcome (DL/FS ratio) | HC-07 | HC-09 | HC-12 | HC-14 | HC-11 | Ratio, 4 donors | 95% CI low | 95% CI high | p | Ratio, 5 donors | 95% CI low | 95% CI high | p |
| Modulus, Hertz (manuscript model) | 3.2176 | 2.2121 | 3.0532 | 2.5308 | 0.9262 | 2.7233 | 2.0689 | 3.5846 | 0.0014 | 2.1949 | 1.1725 | 4.1089 | 0.0253 |
| Modulus, bonded layer (main correction) | 1.8992 | 1.4193 | 1.7509 | 1.5501 | 0.8197 | 1.6446 | 1.3396 | 2.019 | 0.0045 | 1.4308 | 0.9488 | 2.1576 | 0.0727 |
| Modulus, bonded layer, my numerical solution | 1.731 | 1.3128 | 1.5877 | 1.4221 | 0.8049 | 1.5051 | 1.2404 | 1.8262 | 0.0067 | 1.328 | 0.9161 | 1.9251 | 0.1012 |
| Modulus, unbonded layer (upper bound, not applicable) | 2.2832 | 1.656 | 2.1274 | 1.8388 | 0.855 | 1.9611 | 1.5587 | 2.4674 | 0.0026 | 1.6611 | 1.0213 | 2.7017 | 0.0443 |
| sGAG per wet weight (manuscript measure) | 2.5351 | 2.1471 | 2.6582 | 2.3425 | 1.3282 | 2.4128 | 2.0787 | 2.8006 | 0.0003 | 2.1413 | 1.5143 | 3.0278 | 0.0036 |
| sGAG per construct | 1.02 | 0.9499 | 1.0301 | 0.9601 | 0.9701 | 0.9894 | 0.9265 | 1.0565 | 0.6405 | 0.9855 | 0.9414 | 1.0316 | 0.4246 |
| sGAG per DNA | 1.0085 | 0.9687 | 1.0099 | 0.9885 | 0.9698 | 0.9938 | 0.9632 | 1.0253 | 0.5698 | 0.9889 | 0.9644 | 1.0141 | 0.2856 |
| sGAG per dry weight | 1.0675 | 0.9683 | 1.0336 | 0.9696 | 1.0298 | 1.0089 | 0.934 | 1.0897 | 0.7396 | 1.013 | 0.9604 | 1.0685 | 0.5374 |
| DNA per construct | 1.0106 | 0.9799 | 1.0198 | 0.97 | 1 | 0.9949 | 0.9576 | 1.0336 | 0.6976 | 0.9959 | 0.9704 | 1.0221 | 0.6831 |
| Wet weight | 0.4026 | 0.4425 | 0.3877 | 0.4102 | 0.7318 | 0.4102 | 0.3755 | 0.4482 | 0.0001 | 0.4606 | 0.3322 | 0.6387 | 0.0028 |
| Dry weight | 0.955 | 0.9785 | 0.9941 | 0.99 | 0.9425 | 0.9793 | 0.9516 | 1.0078 | 0.1029 | 0.9718 | 0.9443 | 1.0002 | 0.0509 |
| Hydrated volume | 0.3941 | 0.4508 | 0.3852 | 0.4111 | 0.7315 | 0.4096 | 0.3667 | 0.4574 | 0.0001 | 0.4599 | 0.3304 | 0.6401 | 0.0029 |
| Thickness | 0.4288 | 0.4735 | 0.4208 | 0.4444 | 0.7543 | 0.4414 | 0.4064 | 0.4795 | 0.0001 | 0.4913 | 0.363 | 0.6651 | 0.0029 |
| sGAG released to medium | 2.3274 | 1.9397 | 2.6108 | 1.9859 | 1.7055 | 2.1995 | 1.7603 | 2.7484 | 0.0015 | 2.0904 | 1.7005 | 2.5698 | 0.0006 |
| sGAG total (retained + released) | 1.3026 | 1.2068 | 1.3712 | 1.1991 | 1.1289 | 1.268 | 1.1446 | 1.4046 | 0.0051 | 1.2389 | 1.1271 | 1.3617 | 0.0033 |
| COL2A1, to GAPDH (manuscript) | 2.395 | 1.9634 | 2.4623 | 2.1043 | 1.8319 | 2.2217 | 1.8735 | 2.6347 | 0.0007 | 2.1376 | 1.8264 | 2.5018 | 0.0002 |
| ACAN, to GAPDH (manuscript) | 2.5024 | 2.0994 | 2.555 | 2.1987 | 1.7371 | 2.3308 | 1.9997 | 2.7168 | 0.0004 | 2.1977 | 1.8114 | 2.6664 | 0.0003 |
| SOX9, to GAPDH (manuscript) | 2.2243 | 2.1535 | 2.2553 | 2.114 | 1.8404 | 2.1861 | 2.0856 | 2.2913 | 0 | 2.1121 | 1.9097 | 2.3359 | 0 |
| COL2A1, to RPL13A + RNA18S | 1.0425 | 0.9493 | 1.0329 | 0.9806 | 1.0175 | 1.0006 | 0.9326 | 1.0735 | 0.9808 | 1.0039 | 0.9565 | 1.0538 | 0.8329 |
| ACAN, to RPL13A + RNA18S | 1.0892 | 1.0151 | 1.0718 | 1.0246 | 0.9648 | 1.0497 | 0.9941 | 1.1084 | 0.0658 | 1.0322 | 0.9725 | 1.0955 | 0.214 |
| SOX9, to RPL13A + RNA18S | 0.9682 | 1.0413 | 0.9461 | 0.9851 | 1.0222 | 0.9845 | 0.9225 | 1.0507 | 0.5008 | 0.9919 | 0.9449 | 1.0414 | 0.6683 |
| COL1A1, to RPL13A + RNA18S | 2.2191 | 1.8004 | 2.2974 | 1.9252 | 1.15 | 2.0503 | 1.7059 | 2.4642 | 0.0011 | 1.8264 | 1.2944 | 2.577 | 0.0083 |
| ACTA2, to RPL13A + RNA18S | 2.9349 | 2.2115 | 3.1383 | 2.5462 | 1.1109 | 2.6836 | 2.0947 | 3.4381 | 0.0011 | 2.2496 | 1.3406 | 3.7748 | 0.0122 |
| COL1A1 / COL2A1 | 2.1287 | 1.8965 | 2.2243 | 1.9634 | 1.1303 | 2.0491 | 1.8243 | 2.3016 | 0.0003 | 1.8192 | 1.2954 | 2.5548 | 0.0081 |
| GAPDH, to RPL13A + RNA18S | 0.4353 | 0.4835 | 0.4195 | 0.466 | 0.5554 | 0.4504 | 0.4065 | 0.4989 | 0.0001 | 0.4697 | 0.4102 | 0.5378 | 0.0001 |
| 6a  Donor means behind the modulus and composition ratios |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Measure and group | HC-07 | HC-09 | HC-12 | HC-14 | HC-11 | Mean, 4 donors |   |   |   | Mean, 5 donors |   |   |   |
| E Hertz (kPa) FS | 18.9907 | 21.4701 | 17.5327 | 19.6521 | 20.4164 | 19.4114 |   |   |   | 19.6124 |   |   |   |
| E Hertz (kPa) DL | 61.1045 | 47.4947 | 53.5312 | 49.7361 | 18.9094 | 52.9666 |   |   |   | 46.1552 |   |   |   |
| E bonded layer (kPa) FS | 13.5443 | 15.2429 | 12.4288 | 14.0367 | 14.63 | 13.8132 |   |   |   | 13.9765 |   |   |   |
| E bonded layer (kPa) DL | 25.7229 | 21.6338 | 21.7613 | 21.7579 | 11.9917 | 22.719 |   |   |   | 20.5735 |   |   |   |
| sGAG (µg/construct) FS | 210.3 | 188.25 | 196.25 | 230.325 | 221.275 | 206.281 |   |   |   | 209.28 |   |   |   |
| sGAG (µg/construct) DL | 214.5 | 178.825 | 202.15 | 221.125 | 214.65 | 204.15 |   |   |   | 206.25 |   |   |   |
| Wet weight (mg) FS | 50.925 | 50.4 | 49.4 | 51.8 | 51.925 | 50.6313 |   |   |   | 50.89 |   |   |   |
| Wet weight (mg) DL | 20.5 | 22.3 | 19.15 | 21.25 | 38 | 20.8 |   |   |   | 24.24 |   |   |   |
| 6b  The excluded donor: contact time against outcome |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | HC-07 | HC-09 | HC-12 | HC-14 | HC-11 |   |   |   |   |   |   |   |   |
| Sessions in contact (of 20) | 5 | 5 | 5 | 5 | 10 |   |   |   |   |   |   |   |   |
| Thickness DL/FS | 0.4288 | 0.4735 | 0.4208 | 0.4444 | 0.7543 |   |   |   |   |   |   |   |   |
| Modulus DL/FS, bonded layer | 1.8992 | 1.4193 | 1.7509 | 1.5501 | 0.8197 |   |   |   |   |   |   |   |   |
| ACTA2 fold | 2.9349 | 2.2115 | 3.1383 | 2.5462 | 1.1109 |   |   |   |   |   |   |   |   |
| COL1A1 fold | 2.2191 | 1.8004 | 2.2974 | 1.9252 | 1.15 |   |   |   |   |   |   |   |   |
| HC-11 was compressed for twice as many sessions as the others, contracted least, had the smallest rise in ACTA2 and COL1A1, and did not stiffen. One donor cannot prove a mechanism, but it runs against compression being the direct cause. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 7 Correlation**

| 7  Does sGAG explain stiffness? |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| R2 from simple linear regression on construct means (tab 3). "All" mixes FS and DL; "within" looks inside one group, where a causal link should still show. |   |   |   |   |   |   |   |   |
| Modulus v composition | All 32 (4 donors) | Within FS (16) | Within DL (16) | p within FS | p within DL | All 40 (5 donors) | Within FS (20) | Within DL (20) |
| Hertz v sGAG / wet weight (manuscript Fig. 5) | 0.9074 | 0.0032 | 0.2117 | 0.8351 | 0.0729 | 0.8855 | 0.0131 | 0.7389 |
| Hertz v sGAG per construct | 0 | 0.0008 | 0.1028 | 0.9185 | 0.2261 | 0.0106 | 0.0038 | 0.0101 |
| Bonded layer v sGAG / wet weight | 0.8032 | 0.004 | 0.0292 | 0.8169 | 0.5269 | 0.7536 | 0.0169 | 0.6116 |
| Bonded layer v sGAG per construct | 0 | 0.0001 | 0.0381 | 0.9715 | 0.469 | 0.0125 | 0.0081 | 0.02 |
| Hertz v dry / wet weight (solids fraction) | 0.9306 | 0.0204 | 0.1386 | 0.5976 | 0.1556 | 0.9218 | 0.0162 | 0.844 |
| Hertz v wet weight (shrinkage alone) | 0.9341 | 0.0361 | 0.2285 | 0.4807 | 0.0611 | 0.8695 | 0.0108 | 0.8736 |
| • The manuscript R2 of 0.91 is the gap between two clusters. Within each group it falls to almost nothing in FS and to 0.21 in DL. |   |   |   |   |   |   |   |   |
| • sGAG per construct, the amount actually deposited, explains none of the variance. |   |   |   |   |   |   |   |   |
| • Both axes of Fig. 5 carry construct shrinkage: thickness inflates Hertz modulus and wet weight divides sGAG. |   |   |   |   |   |   |   |   |
| • Wet weight or solids fraction alone does as well as sGAG/wet weight, so Fig. 5 cannot single out proteoglycan. |   |   |   |   |   |   |   |   |
| • With HC-11 added, the within-DL R2 for sGAG/wet weight rises. That is a between-donor difference in shrinkage (HC-11 shrank least), not more sGAG: the per-construct row stays near zero. |   |   |   |   |   |   |   |   |

**Sheet: 8 Layer check**

| 8  Numerical check of the finite-thickness correction |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Rigid sphere (parabolic profile), R = 3 mm, frictionless contact, elastic layer of thickness h. Solved outside Excel and pasted as values; the rest of the workbook is live formulas. |   |   |   |   |   |   |   |
| a/h = sqrt(R d)/h | Bonded, v=0.5, numerical | Bonded, polynomial fit | Bonded, published series | Unbonded, v=0.5, numerical | Unbonded, polynomial fit | Bonded, v=0.45, numerical | Bonded, v=0.40, numerical |
| 0.1 | 1.1291 | 1.1295 | 1.1269 | 1.0811 | 1.0811 | 1.1171 | 1.1084 |
| 0.15 | 1.2078 | 1.2079 | 1.2015 | 1.1271 | 1.1271 | 1.1872 | 1.1725 |
| 0.2 | 1.2979 | 1.2977 | 1.2842 | 1.1771 | 1.1771 | 1.2662 | 1.2439 |
| 0.25 | 1.4009 | 1.4006 | 1.3758 | 1.2312 | 1.2312 | 1.3549 | 1.3232 |
| 0.3 | 1.5182 | 1.5181 | 1.4769 | 1.2896 | 1.2896 | 1.4543 | 1.411 |
| 0.35 | 1.6513 | 1.6514 | 1.5882 | 1.3524 | 1.3524 | 1.5649 | 1.5075 |
| 0.4 | 1.8014 | 1.8016 | 1.7102 | 1.4195 | 1.4195 | 1.6871 | 1.613 |
| 0.45 | 1.9694 | 1.9696 | 1.8437 | 1.4911 | 1.4911 | 1.8212 | 1.7272 |
| 0.5 | 2.1562 | 2.1563 | 1.9895 | 1.5668 | 1.5668 | 1.9671 | 1.8499 |
| 0.55 | 2.3622 | 2.3621 | 2.1481 | 1.6467 | 1.6467 | 2.1245 | 1.9807 |
| 0.6 | 2.5878 | 2.5876 | 2.3204 | 1.7304 | 1.7304 | 2.293 | 2.1191 |
| 0.65 | 2.8331 | 2.833 | 2.5071 | 1.8177 | 1.8177 | 2.4721 | 2.2645 |
| 0.7 | 3.0982 | 3.0983 | 2.7089 | 1.9082 | 1.9082 | 2.6612 | 2.4163 |
| • Method: the mixed boundary-value problem is reduced to a Fredholm equation of the second kind by a Hankel transform. |   |   |   |   |   |   |   |
| • Surface kernel, bonded layer: L(k) = \[2K sinh 2k - 4k\] / \[2K cosh 2k + 1 + K^2 + 4k^2\], K = 3 - 4v, k = wavenumber x h. Unbonded (frictionless base): L(k) = \[cosh 2k - 1\] / \[sinh 2k + 2k\]. |   |   |   |   |   |   |   |
| • Contact radius is found from zero pressure at the edge. 80 Gauss-Legendre points; halving them changes nothing to 6 figures. For a very thick layer (a/h = 0.01) the factor returns to 1.01. |   |   |   |   |   |   |   |
| • Table entries are force / Hertz force at 80 µm for the same modulus and v. Polynomial fits agree with the numerical values to 0.001. |   |   |   |   |   |   |   |
| • The published series agrees to about 2% at FS thickness (a/h 0.27) and reads about 10% low at DL thickness (a/h 0.60). It therefore favours the authors slightly: ratio 1.64 with the series, 1.51 with my solution. |   |   |   |   |   |   |   |
| • A little compressibility (v = 0.45 or 0.40) lowers the factor in both groups and does not rescue the Hertz ratio (below). |   |   |   |   |   |   |   |
| DL/FS modulus ratio at group-mean thickness (Hertz ratio / factor ratio) |   |   |   |   |   |   |   |
| Case | Factor FS | Factor DL | Modulus ratio DL/FS |   |   |   |   |
| Bonded, v = 0.50 | 1.4343 | 2.5865 | 1.5131 |   |   |   |   |
| Bonded, v = 0.45 | 1.3834 | 2.2921 | 1.6469 |   |   |   |   |
| Bonded, v = 0.40 | 1.3485 | 2.1184 | 1.737 |   |   |   |   |

**Sheet: D Donors**

| donor | age\_y | sex | site | viability\_at\_casting\_pct | passage | cast\_date | analysed |
|---|---|---|---|---|---|---|---|
| HC-07 | 34 | F | knee, lateral femoral condyle | 94 | 2 | 2025-09-05 | Y |
| HC-09 | 41 | M | knee, medial femoral condyle | 92 | 2 | 2025-09-26 | Y |
| HC-11 | 38 | M | knee, lateral femoral condyle | 93 | 2 | 2025-10-17 | N |
| HC-12 | 29 | F | knee, medial femoral condyle | 95 | 2 | 2025-11-07 | Y |
| HC-14 | 45 | M | knee, lateral femoral condyle | 91 | 2 | 2026-01-09 | Y |

**Sheet: D Morphometry**

| construct\_id | donor | group | culture\_day | thickness\_mm | diameter\_mm |
|---|---|---|---|---|---|
| HC-07-FS-1 | HC-07 | FS | 0 | 1.99 | 6 |
| HC-07-FS-1 | HC-07 | FS | 3 | 1.98 | 5.99 |
| HC-07-FS-1 | HC-07 | FS | 7 | 1.96 | 5.97 |
| HC-07-FS-1 | HC-07 | FS | 10 | 1.95 | 5.95 |
| HC-07-FS-1 | HC-07 | FS | 14 | 1.92 | 5.93 |
| HC-07-FS-1 | HC-07 | FS | 21 | 1.86 | 5.87 |
| HC-07-FS-1 | HC-07 | FS | 28 | 1.83 | 5.83 |
| HC-07-FS-2 | HC-07 | FS | 0 | 2 | 5.98 |
| HC-07-FS-2 | HC-07 | FS | 3 | 1.99 | 5.97 |
| HC-07-FS-2 | HC-07 | FS | 7 | 1.98 | 5.94 |
| HC-07-FS-2 | HC-07 | FS | 10 | 1.95 | 5.91 |
| HC-07-FS-2 | HC-07 | FS | 14 | 1.92 | 5.87 |
| HC-07-FS-2 | HC-07 | FS | 21 | 1.89 | 5.81 |
| HC-07-FS-2 | HC-07 | FS | 28 | 1.85 | 5.76 |
| HC-07-FS-3 | HC-07 | FS | 0 | 2.01 | 6.01 |
| HC-07-FS-3 | HC-07 | FS | 3 | 1.99 | 6 |
| HC-07-FS-3 | HC-07 | FS | 7 | 1.97 | 5.98 |
| HC-07-FS-3 | HC-07 | FS | 10 | 1.97 | 5.96 |
| HC-07-FS-3 | HC-07 | FS | 14 | 1.95 | 5.94 |
| HC-07-FS-3 | HC-07 | FS | 21 | 1.9 | 5.89 |
| HC-07-FS-3 | HC-07 | FS | 28 | 1.88 | 5.85 |
| HC-07-FS-4 | HC-07 | FS | 0 | 2.01 | 6.01 |
| HC-07-FS-4 | HC-07 | FS | 3 | 2.01 | 6 |
| HC-07-FS-4 | HC-07 | FS | 7 | 1.99 | 5.98 |
| HC-07-FS-4 | HC-07 | FS | 10 | 1.97 | 5.96 |
| HC-07-FS-4 | HC-07 | FS | 14 | 1.96 | 5.94 |
| HC-07-FS-4 | HC-07 | FS | 21 | 1.91 | 5.89 |
| HC-07-FS-4 | HC-07 | FS | 28 | 1.88 | 5.84 |
| HC-07-DL-1 | HC-07 | DL | 0 | 2.02 | 6 |
| HC-07-DL-1 | HC-07 | DL | 3 | 1.95 | 5.97 |
| HC-07-DL-1 | HC-07 | DL | 7 | 1.77 | 5.9 |
| HC-07-DL-1 | HC-07 | DL | 10 | 1.6 | 5.84 |
| HC-07-DL-1 | HC-07 | DL | 14 | 1.35 | 5.76 |
| HC-07-DL-1 | HC-07 | DL | 21 | 1.03 | 5.64 |
| HC-07-DL-1 | HC-07 | DL | 28 | 0.84 | 5.57 |
| HC-07-DL-2 | HC-07 | DL | 0 | 1.99 | 6.01 |
| HC-07-DL-2 | HC-07 | DL | 3 | 1.91 | 5.99 |
| HC-07-DL-2 | HC-07 | DL | 7 | 1.73 | 5.93 |
| HC-07-DL-2 | HC-07 | DL | 10 | 1.56 | 5.87 |
| HC-07-DL-2 | HC-07 | DL | 14 | 1.32 | 5.79 |
| HC-07-DL-2 | HC-07 | DL | 21 | 0.99 | 5.68 |
| HC-07-DL-2 | HC-07 | DL | 28 | 0.78 | 5.61 |
| HC-07-DL-3 | HC-07 | DL | 0 | 2 | 5.98 |
| HC-07-DL-3 | HC-07 | DL | 3 | 1.92 | 5.95 |
| HC-07-DL-3 | HC-07 | DL | 7 | 1.72 | 5.88 |
| HC-07-DL-3 | HC-07 | DL | 10 | 1.55 | 5.81 |
| HC-07-DL-3 | HC-07 | DL | 14 | 1.31 | 5.72 |
| HC-07-DL-3 | HC-07 | DL | 21 | 1 | 5.6 |
| HC-07-DL-3 | HC-07 | DL | 28 | 0.78 | 5.53 |
| HC-07-DL-4 | HC-07 | DL | 0 | 1.99 | 6.01 |
| HC-07-DL-4 | HC-07 | DL | 3 | 1.92 | 5.99 |
| HC-07-DL-4 | HC-07 | DL | 7 | 1.74 | 5.93 |
| HC-07-DL-4 | HC-07 | DL | 10 | 1.58 | 5.87 |
| HC-07-DL-4 | HC-07 | DL | 14 | 1.34 | 5.79 |
| HC-07-DL-4 | HC-07 | DL | 21 | 1.02 | 5.68 |
| HC-07-DL-4 | HC-07 | DL | 28 | 0.79 | 5.61 |
| HC-09-FS-1 | HC-09 | FS | 0 | 1.98 | 6 |
| HC-09-FS-1 | HC-09 | FS | 3 | 1.97 | 6 |
| HC-09-FS-1 | HC-09 | FS | 7 | 1.96 | 5.97 |

… (221 more rows in the original file)

… (5 more sheets in the original file: D Indentation, D Biochem, D Medium\_sGAG, D qPCR\_Ct, D Log)

## JETM-2026-0318R1\_reviewer3\_report.docx

[Open the file](output/JETM-2026-0318R1_reviewer3_report.docx) · Word document, 211 KB

#### Journal of Engineered Tissue Mechanics: reviewer report

| **Manuscript number** | JETM-2026-0318R1                                                                                                                                          |
|-----------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| Title                 | Twenty-eight days of dynamic compression nearly triples the stiffness and doubles the matrix content of chondrocyte-laden gelatin methacryloyl constructs |
| Round                 | Revision 1 (second round of review)                                                                                                                       |
| Reviewer number       | 3                                                                                                                                                         |
| Date                  | 13 November 2026                                                                                                                                          |

##### Part A. Comments to the authors

Sent to the authors as written.

###### Summary and overall view

The manuscript claims that 28 days of dynamic compression raise the modulus of human chondrocyte-laden GelMA 2.7-fold and its sGAG content 2.4-fold, that chondrogenic genes rise more than twofold, that proteoglycan deposition explains the stiffening, and that the constructs approach load-bearing use.

I reviewed the revised paper independently and recalculated each main result from the deposited data and actuator log. The reported numbers can be reproduced with the stated methods. The question matters, and the unusually complete deposit made this review possible. But the data do not support the conclusions. The platen stopped touching the analysed constructs after the first week. Much of the modulus gain comes from using a half-space model on thin, bonded discs. sGAG per construct did not change. The gene result comes from the reference gene.

The data do show something of interest: a short period of compression, then three weeks without contact, was accompanied by marked construct contraction, a smaller and donor-dependent rise in modulus, and twice as much sGAG released to the medium. Table A1 sets out what each claim could say instead.

Comments 2, 3, 4, 6 and 7 are new. Comments 1 and 5 return to first-round comments 2.2 and 2.1. Comments 2 to 7 can be addressed by re-analysis and rewriting; comment 1 cannot. Ratios are DL/FS with 95% confidence intervals, taking the donor as the unit.

**Table A1. Main claims, the deposited data, and wording the data support**

| **Claim**            | **Reported**                                                   | **Deposited data**                                                                                                           | **Supported wording**                                                                                                                                                    |
|----------------------|----------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Loading (title, 2.4) | 28 days, 20 sessions, 72,000 cycles                            | Contact in 5 sessions (18,000 cycles) for the four analysed donors; 10 sessions for HC-11, the last marginal                 | “The platen ran for 20 sessions. Constructs were compressed only in the first 5 (10 in one donor), at a strain that fell as they thinned.”                               |
| Stiffness (3.1)      | 19.4 to 53.0 kPa, 2.7-fold                                     | Four donors: 13.8 to 22.7 kPa, 1.64 (1.34 to 2.02). Five donors: 14.0 to 20.6 kPa, 1.43 (0.95 to 2.16), p = 0.07             | “Corrected for thickness, modulus was higher in DL in four of five donors (ratio 1.43, 95% CI 0.95 to 2.16).”                                                            |
| sGAG (3.2)           | 4.1 to 9.9 µg/mg wet weight, 2.4-fold; more deposited per cell | Per construct: 206 and 204 µg, 0.99 (0.93 to 1.06). Released: 62 and 136 µg, 2.20 (1.76 to 2.75). Five donors: 0.99 and 2.09 | “sGAG retained per construct and per cell was unchanged. Concentration rose because constructs lost water. DL cultures released about twice as much sGAG to the medium.” |
| Genes (3.3)          | COL2A1 2.2, ACAN 2.3, SOX9 2.2                                 | To RPL13A and RNA18S: 1.00, 1.05, 0.98; COL1A1 2.1, ACTA2 2.7. Five donors: 1.00, 1.03, 0.99; 1.8, 2.2                       | “Chondrogenic transcripts were unchanged. COL1A1 and ACTA2 rose.”                                                                                                        |
| Mechanism (3.4)      | sGAG explains over 90% of variance (R² = 0.91)                 | Within FS R² = 0.003; within DL 0.21. Against sGAG per construct, 0.000                                                      | “Stiffening accompanied loss of volume. Retained sGAG did not account for it.”                                                                                           |
| Use (4, 5)           | Approaches native stiffness; load-bearing; release step        | 22.7 kPa is about 2 to 5% of native (order 0.5 to 1 MPa)                                                                     | “The constructs remain far softer than native cartilage. Load-bearing use was not tested.”                                                                               |
| Title                | Nearly triples stiffness, doubles matrix                       | As above                                                                                                                     | “Contraction, altered stiffness and increased sGAG release in chondrocyte-laden GelMA after an initial period of dynamic compression”                                    |

###### Major comments

**1. The constructs were not compressed for 28 days (raised before as 2.2)**

*Location.* Title; abstract; Section 2.4; S1.2 to S1.4; reply 2.2.

*Evidence.* The lower platen stop stayed at 1.80 mm. By day 7 every tracked DL construct from the four analysed donors was thinner than that (thickest 1.78 mm). Peak dish force fell from 332–340 mN on day 0 to 119–142 mN on day 4. From day 7 it never exceeded 5 mN, the reading you give for a dish with no constructs. These constructs therefore received 5 of 20 sessions, at a strain that fell from 10% to about 4%. “COMPLETE” in the log records actuator travel, not deformation of the constructs.

*Needed.* A claim about 28 days of compression needs new cultures in which the platen finds the construct surface before each session, with achieved strain and force reported. Include a platen that moves without contact (FS dishes had no platen) and a group compressed in week 1 only. Without these, the title, abstract, methods and conclusions must describe what was delivered.

**2. The modulus is inflated by finite thickness (new)**

*Location.* Section 2.6, lines 80–86; Section 3.1; Fig. 2; Table 1; Fig. S1; reply 1.1.

*Evidence.* Eq. 1 assumes an infinitely deep sample. For a sphere the test is contact radius against thickness, not depth against thickness. Here the radius is √(Rδ) = 0.49 mm, which is 0.27 of thickness in FS and 0.60 in DL. A 10% depth rule does not protect against this with a 3 mm sphere on a glued gel, so I disagree with removing the correction.

Your force data show the problem. A valid modulus should not depend on depth, yet from 20 to 80 µm the Hertz value climbs from 33.7 to 53.0 kPa in DL and from 16.3 to 19.4 kPa in FS. With the solution for an incompressible layer bonded to a rigid base (Dimitriadis et al., Biophys J 2002;82:2798–2810) it is constant with depth: 13.8 kPa in FS and 22.7 kPa in DL. The ratio is 1.64 (1.34 to 2.02), not 2.7.

*Needed.* Apply a bonded-layer correction using each construct’s thickness, show that the result is independent of depth, and revise every modulus, figure and statement that uses it.

**3. sGAG was concentrated, not increased (new)**

*Location.* Title; abstract; Section 3.2, lines 119–122; Fig. 3A; Table 1.

*Evidence.* DL wet weight was 20.8 mg against 50.6 mg in FS. sGAG per construct was the same (204 and 206 µg), as was sGAG per µg DNA (31.6 and 31.8). The 2.4-fold rise is entirely the smaller denominator, so “each cell deposited more” is contradicted.

The deposited medium data, not mentioned in the Results, show that DL constructs released 136 µg each against 62 µg. Retained plus released sGAG was 1.27-fold higher (1.14 to 1.40), but all of the extra was in the medium, and the share retained fell from 77% to 60%.

*Needed.* Report sGAG per construct, per DNA and released, with wet and dry weights. Discuss why the additional sGAG was not retained.

**4. The gene result comes from GAPDH (new)**

*Location.* Section 3.3; Fig. 4; lines 130–132 and 154–157.

*Evidence.* With equal RNA input, GAPDH Ct was 1.05–1.25 cycles higher in DL in the four donors. RPL13A and RNA18S moved by no more than 0.04. Normalised to those two, COL2A1, ACAN and SOX9 are unchanged (1.00, 1.05, 0.98), while COL1A1 rises 2.1-fold (1.7 to 2.5) and ACTA2 2.7-fold (2.1 to 3.4). COL1A1 doubles relative to COL2A1 whichever reference is used. This suggests a fibroblastic, contractile shift, not a reinforced chondrogenic phenotype.

*Needed.* Normalise to validated stable genes, report all five targets, and withdraw the claims that loading reinforces the phenotype and that cells were “still responding” on day 28. In the analysed donors, compression had ended 24 days earlier.

**5. One donor was excluded on the outcome, and n is not donors (2.1 raised before; exclusion new)**

*Location.* Lines 58 and 99–104; all figures; S2; deposit README.

*Evidence.* The README says HC-11 was left out because its modulus did not rise. That selects donors on the result being tested, and the paper does not give the reason. HC-11 is informative: it stayed in contact for twice as many sessions, contracted least and did not stiffen (corrected ratio 0.82). With it included the modulus ratio is 1.43 (0.95 to 2.16, p = 0.07).

Stating how n = 48 is made up does not answer comment 2.1. Sites and wells are repeated measures, and there was one dish per donor and group, so n is the number of donors.

*Needed.* Include all five donors, use a donor-paired or mixed-effects analysis, and state any exclusion rule set before the data were seen.

**6. The data do not show that sGAG caused the stiffening (new)**

*Location.* Abstract; Section 3.4; Fig. 5; lines 144–148, 158–159 and 172–173.

*Evidence.* R² = 0.91 reflects the gap between two clusters. Within FS it is 0.003 and within DL 0.21 (p = 0.07); against sGAG per construct it is 0.000. Shrinkage enters both axes, through the Hertz modulus and through wet weight. The same dry mass (5.5 and 5.6 mg) packed into 41% of the volume is a simpler explanation. In the four donors about 79% of the thinning came after day 7, so it was not “consolidation under load”. With ACTA2 raised, contraction by the cells is a plausible cause.

*Needed.* Remove the causal claim. To test contraction, add acellular constructs or a contractility inhibitor.

**7. The clinical claims go beyond the evidence (new text in this version)**

*Location.* Lines 17–18, 162–165 and 173–174.

*Evidence.* Native cartilage modulus is of the order of 0.5 to 1 MPa. The corrected 22.7 kPa is about 2 to 5% of that. No load-bearing, fatigue or implantation test was done.

*Needed.* Delete the statements on load-bearing defects, omitting protected rehabilitation, and a routine release step.

###### Minor comments

1\. “Matrix content” in the title should be “sGAG”. Collagen was not measured.

2\. Line 85: 80 µm exceeds one-tenth of thickness in 8 of 16 DL constructs (up to 11%).

3\. Plot thickness and peak force against time. Fig. 1B shows contact that was lost after week 1.

4\. In Fig. S1 the DL points at 20–60 µm lie below the Hertz line. Say so and explain it (comment 2).

5\. State whether sGAG released in the three days before loading was measured.

6\. Forces were about 0.1–5 mN on a 250 mN load cell. Give its calibration and noise in that range.

7\. Give amplification efficiencies for all eight assays.

##### Part B. Confidential to the editor

Not sent to the authors.

###### Recommendation (mark one)

☐ Accept

☐ Minor revision

☐ Major revision

**☒ Reject, resubmission invited**

☐ Reject

###### Ratings (1 poor to 5 excellent)

| **Criterion**                 | **Rating** | **Note**                                                                                                           |
|-------------------------------|------------|--------------------------------------------------------------------------------------------------------------------|
| Soundness of methods          | 2          | Sound design on paper, but the loading was lost after week 1 and the modulus model does not fit thin bonded discs. |
| Support for conclusions       | 1          | None of the main conclusions stands as written.                                                                    |
| Statistics and data reporting | 2          | Very good deposit. Wrong unit for n, donor excluded on the outcome, unstable reference gene.                       |
| Importance to the field       | 4          | Long-term loading of human cells in GelMA is worth settling.                                                       |
| Clarity                       | 3          | Well written, but key facts are only in the deposit.                                                               |

###### Comments to the editor

**Recommendation**

Reject, resubmission invited. The title claim is that 28 days of dynamic compression nearly triples stiffness and doubles matrix. The authors’ own log shows that the analysed constructs were compressed for five sessions in the first week and not at all afterwards. The claim has not been tested, and no re-analysis can test it.

**What their data support**

Ratios are loaded (DL) over free-swelling (FS) constructs, with 95% CI by donor. All trace to the “Key numbers” tab of the workbook.

| **Claim**               | **Paper says**             | **Their data say**                                                                                                   | **Can they fix it with data in hand?** |
|-------------------------|----------------------------|----------------------------------------------------------------------------------------------------------------------|----------------------------------------|
| 28 days of compression  | 20 sessions, 72,000 cycles | 5 sessions, 18,000 cycles. From day 7 peak force was at most 5 mN, the same as an empty dish                         | **No.** Needs new cultures             |
| Stiffness               | 2.7-fold                   | 1.64-fold (1.34 to 2.02) in their four donors; 1.43-fold (0.95 to 2.16, p = 0.07) with the fifth donor they left out | Yes                                    |
| sGAG                    | 2.4-fold                   | No change per construct (0.99, 0.93 to 1.06). Release to the medium 2.2-fold (1.76 to 2.75)                          | Yes                                    |
| Chondrogenic genes      | 2.2 to 2.3-fold            | No change with stable reference genes (0.98 to 1.05). COL1A1 2.1-fold and ACTA2 2.7-fold, not reported in the paper  | Yes                                    |
| sGAG explains stiffness | R² = 0.91                  | 0.003 within FS, 0.21 within DL; 0.000 against sGAG per construct                                                    | Yes, by withdrawing it                 |
| Load-bearing use        | “Approaching” native       | About 2 to 5% of native stiffness                                                                                    | Yes, by withdrawing it                 |

(picture)

**Figure B1.** (A) Peak force on each loaded dish, session means. (B) Reported ratios (open) beside re-analysed ratios (filled), four donors unless stated.

**Why this category**

**Not accept or minor revision.** Each headline result changes materially when recalculated from the deposit.

**Not a second major revision.** The one major revision was used on 21 August. Section 4 of the guidelines allows another only if every major point can be settled with data already held. The stiffness, sGAG, gene, donor, mechanism and clinical points can be. The loading point cannot. If the authors chose to rewrite this as a study of one week of compression, that would be a different paper, which the guidelines also treat as a new submission.

**Not outright rejection.** The question is good, the deposit is open and thorough, and the contraction and sGAG release are worth reporting properly.

**How sure I am**

**Loading: very sure.** Force and thickness are separate measurements and agree. The fifth donor (HC-11, left out of the paper’s analysis) thinned more slowly and lost contact later, as expected.

**Modulus: sure that 2.7 is too high.** The published correction I used is the cautious one. My own numerical solution of the same contact problem gives about 1.5 for the four donors. The precise value is less certain than the direction.

**sGAG and genes: very sure of the arithmetic.** sGAG per construct and the three chondrogenic genes are flat in every one of the five donors.

**Cause of the contraction: not known.** Cell contraction fits the data but was not tested. With four or five donors the intervals are wide, and the five-donor modulus result does not prove that there is no effect.

**About the earlier round**

**The modulus correction was removed at Reviewer 1’s request (1.1).** The 10% rule compares depth with thickness; for a sphere it is the width of contact that matters. The rule was misapplied, and the 2.7-fold headline came in with that change. The authors did as they were asked, and the decision letter should acknowledge this. I have not seen the first version, so I cannot say whether the old Eq. 2 was right. My comment 2 in Part A contradicts 1.1 directly, so please tell the authors which to follow.

**Reviewer 1’s acceptance** rests on mechanics, biochemistry and gene expression all pointing the same way. On re-analysis they do not. The report does not mention the log or the deposit.

**Reviewer 2 asked the right questions.** On 2.2 (was the loading delivered?) the authors answered “Yes”, and their log shows otherwise. On 2.1 (what is n?) they described n but did not change the analysis. Both remain open.

I see no sign of concealment: the log, the fifth donor, the medium data and the extra genes were all deposited by the authors. The reply to 2.2 and the reason for leaving out HC-11 do need correcting in any new version.

**January issue**

I would not hold the lead slot for this paper. One new culture run takes at least 31 days (3 days of pre-culture and 28 of loading), and several donors are needed. The page budget closes on 16 November.

**Text you could use in the decision letter**

“The deposited actuator log and thickness data show that the platen lost contact with the analysed constructs after the first week, so the study does not test 28 days of dynamic compression. After correction for construct thickness the increase in modulus is 1.64-fold in the four analysed donors and 1.43-fold (95% CI 0.95 to 2.16) when all five are included, not 2.7-fold. sGAG per construct did not change, and the rise in chondrogenic gene expression depends on the choice of GAPDH as reference. We would welcome a new submission with loading that follows the construct surface, a moving-platen control without contact, all donors included, and the analyses corrected as set out by Reviewer 3.”

**Limits of this review**

I had no raw force curves, assay standard curves, qPCR efficiencies or images. Reading COL1A1 and ACTA2 as a shift in cell phenotype rests on two transcripts; a resubmission should go to a chondrocyte biologist as well. The recommendation does not depend on that reading. The native cartilage range is a general literature figure, not from the deposit.

###### Competing interests (state "none" or give details)

None. I do not recognise the work.
