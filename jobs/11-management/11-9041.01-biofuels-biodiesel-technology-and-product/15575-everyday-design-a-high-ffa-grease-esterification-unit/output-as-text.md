# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Area\_110\_Heat\_and\_Material\_Balance\_RevA.xlsx

[Open the file](output/Area_110_Heat_and_Material_Balance_RevA.xlsx) · Excel workbook, 108 KB

**Sheet: Summary**

| Area 110, HFFA grease esterification: heat and material balance |   |   |   |   |
|---|---|---|---|---|
| Backs up PFD-2-110 Rev A. Basis: PDB-26-04 Rev B, bench Run 7C. All numbers on this page are live. |   |   |   |   |
| Result | Per batch | Per day | Unit | Remarks |
| Raw grease in (stream 1) | 18200 | 36400 | lb |   |
| Fresh dry methanol, both stages (2 + 8) | 7461.17 | 14922.3 | lb | Most of it comes back through C-401 |
| 93% acid, both stages (4 + 9) | 190.689 | 381.378 | lb |   |
| Recycled stage 2 layer (3) | 1948.19 | 3896.39 | lb | Steady state: what goes in equals what comes off (11) |
| 50% caustic (13) | 276.118 | 552.235 | lb | To pH 7.0 to 8.5 |
| Treated oil to R-301/R-302 (12) | 19143.1 | 38286.1 | lb |   |
| Neutral wet methanol to TK-405 (14) | 6984.68 | 13969.4 | lb |   |
| Extra 30% methylate at R-301 (15) | 80.129 | 160.258 | lb | On top of the normal catalyst charge |
| Oil lost with the stage 1 upper layer | 275.96 | 551.92 | lb | Skimmed at OWS-409. About 182,000 lb a year |
| Does it work? |   |   |   |   |
| Question | Answer | Limit | Status | Remarks |
| Two batches a day: R-110 hours per batch | 10.0502 | 12 | OK | Batch B starts while batch A is finishing in V-112 |
| C-401 feed, base line full, lb/h | 1512.06 | 1700 | OK | Runs, but with little room to catch up after downtime. See C-401 |
| Treated oil FFA, methanol- and water-free | 0.0044 | 0.005 | OK | Bench end point at 60 min; thin margin |
| Treated oil water | 0.0006 | 0.001 | OK | No drying or stripping step |
| R-110 fill, stage 1, gal | 3691.1 | 4000 | OK | Good to about 19,700 lb of grease per batch |
| Every line on the Checks sheet | 21 | 21 | OK | Lines passing, out of lines checked |
| For the HAZOP on April 28 |   |   |   |   |
| 1. Caustic into a hot stage 1 upper layer would take it past the methanol boiling point. N-117 is designed to cool to 110 °F first, then dose over an hour (Heat sheet). |   |   |   |   |
| 2. Hot water at 190 °F can boil the batch: methanol boils at 148 °F, 8 °F above the reaction temperature. At full jacket flow the boil-up is several times what chilled water can condense. Needs an independent high temperature shutoff. |   |   |   |   |
| 3. V-112 and TK-119 are good for 2 in. WC. Nitrogen pad, vent condenser and VH-2 back pressure have to live inside that. |   |   |   |   |
| 4. P-113 reaches four destinations from one pump. A wrong valve puts stage 1 acid layer in the treated oil tank, or treated oil in N-117. |   |   |   |   |
| 5. Acid before methanol, or acid with the agitator off, should be interlocked out, not left to procedure. |   |   |   |   |
| 6. Treated oil still carries some acid and methanol into R-301/R-302. Their material is not in the documents I have. |   |   |   |   |
| Assumed, because the papers do not say |   |   |   |   |
| 1. Batch A starts at 06:00. N-117 times (cool, dose, pH, pump-out) and its coil U are mine. None of them touch the R-110 or V-112 cycle. |   |   |   |   |
| 2. TK-118 is charged after the fresh methanol, so the layer from the batch before is just ready. One layer held ahead removes the wait; the extra temperature if it is used hot is small and in our favor. |   |   |   |   |
| 3. Acid in the oil is neutralized to Na2SO4 with two methylates per H2SO4. The FFA end point is on oil components only; the trace of acid in the oil is left out. |   |   |   |   |
| 4. Densities and Cp for 30% methylate, and the molecular weights of NaOH and Na2SO4, are standard values. |   |   |   |   |
| 5. The drawing is a snapshot at the Rev B batch size. If the batch size changes here, its stream table has to be reissued. |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Blue on cream = change me; everything else in the workbook follows. The batch size is the first line. |   |   |   |
| Item | Value | Unit | Source |
| Capacity |   |   |   |
| Batch size, raw grease as received | 18200 | lb | Basis Rev B, sec. 2 |
| Batches per day | 2 | 1/d | Basis sec. 2. Cycle and Hourly sheets are drawn for two |
| Operating days | 330 | d/yr | Basis sec. 2 |
| Grease to process | 12000000 | lb/yr | Basis sec. 2 |
| Batch A starts at | 06:00 | clock | Assumed. Batch B follows 12 h later |
| Feed, as received |   |   |   |
| FFA, as oleic | 0.18 | wt% | Basis sec. 3 |
| Moisture | 0.005 | wt% | Basis sec. 3 |
| Insolubles + unsaponifiables | 0.012 | wt% | Basis sec. 3 |
| Recipe, Run 7C |   |   |   |
| Stage 1 methanol, total incl. recycle | 20 | mol/mol FFA | Basis sec. 6, on FFA in the raw grease |
| Stage 1 H2SO4, total incl. recycle | 1 | lb/100 lb | Basis sec. 6, 100% basis, per 100 lb raw grease |
| Stage 2 dry methanol | 9.5 | lb/100 lb | Basis sec. 6, per 100 lb raw grease. Methanol in the oil is extra |
| Stage 2 fresh H2SO4 | 0.3 | lb/100 lb | Basis sec. 6, 100% basis. Acid in the oil is extra |
| End-point FFA, stage 1 | 0.021 | wt% | Run log, 7C st 1 at 60 min. On methanol- and water-free oil |
| End-point FFA, stage 2 | 0.0044 | wt% | Run log, 7C st 2 at 60 min |
| Acid strength | 0.93 | wt% H2SO4 | TK-150. Balance is water and is counted |
| Caustic strength | 0.5 | wt% NaOH | TK-155 |
| Methylate strength | 0.3 | wt% NaOMe | TK-210. Balance is methanol |
| Reaction temperature | 140 | °F | Basis sec. 6 |
| Layer splits, % to the UPPER layer (Run 7C AVG columns) |   |   |   |
| Stage 1: Methanol | 0.84 | % | Run 7C tab, St 1 AVG |
| Stage 1: Water | 0.9 | % | Run 7C tab, St 1 AVG |
| Stage 1: H2SO4 | 0.93 | % | Run 7C tab, St 1 AVG |
| Stage 1: Oil (glycerides, ester, FFA, insol./unsap.) | 0.015 | % | Run 7C tab, St 1 AVG |
| Stage 2: Methanol | 0.6 | % | Run 7C tab, St 2 AVG |
| Stage 2: Water | 0.8 | % | Run 7C tab, St 2 AVG |
| Stage 2: H2SO4 | 0.88 | % | Run 7C tab, St 2 AVG |
| Stage 2: Oil (glycerides, ester, FFA, insol./unsap.) | 0.008 | % | Run 7C tab, St 2 AVG |
| Molecular weights |   |   |   |
| FFA as oleic | 282.5 | lb/lbmol | Basis sec. 7 |
| Methanol | 32.04 | lb/lbmol | Basis sec. 7 |
| Methyl ester | 296.5 | lb/lbmol | Basis sec. 7 |
| Water | 18.02 | lb/lbmol | Basis sec. 7 |
| H2SO4 | 98.08 | lb/lbmol | Basis sec. 7 |
| NaOMe | 54.02 | lb/lbmol | Basis sec. 7 |
| NaOH | 40 | lb/lbmol | Not in the basis, standard value |
| Na2SO4 | 142.04 | lb/lbmol | Not in the basis, standard value |
| Temperatures, densities, heat capacities |   |   |   |
| Raw grease from TK-101, temperature | 115 | °F | Basis sec. 8 |
| Raw grease from TK-101, density | 7.45 | lb/gal | Basis sec. 8 |
| Raw grease from TK-101, Cp | 0.5 | Btu/lb-°F | Basis sec. 8 |
| Raw grease in R-110, density | 7.36 | lb/gal | Basis sec. 8 |
| Methanol from TK-401, temperature | 75 | °F | Basis sec. 8 |
| Methanol from TK-401, density | 6.58 | lb/gal | Basis sec. 8 |
| Methanol from TK-401, Cp | 0.62 | Btu/lb-°F | Basis sec. 8 |
| Methanol in R-110, density | 6.3 | lb/gal | Basis sec. 8 |
| 93% sulfuric acid, temperature | 75 | °F | Basis sec. 8 |
| 93% sulfuric acid, density | 15.2 | lb/gal | Basis sec. 8 |
| 93% sulfuric acid, Cp | 0.35 | Btu/lb-°F | Basis sec. 8 |
| 50% caustic, temperature | 75 | °F | Basis sec. 8 |
| 50% caustic, density | 12.7 | lb/gal | Basis sec. 8 |
| 50% caustic, Cp | 0.78 | Btu/lb-°F | Basis sec. 8 |
| Stage 1 upper layer, temperature | 130 | °F | Basis sec. 8 |
| Stage 1 upper layer, density | 6.7 | lb/gal | Basis sec. 8 |
| Stage 1 upper layer, Cp | 0.62 | Btu/lb-°F | Basis sec. 8 |

… (56 more rows in the original file)

**Sheet: Streams**

| Heat and material balance by stream |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Stream numbers are those on PFD-2-110 Rev A. Steady state with the stage 2 upper layer recycling. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stream | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
| Service | Raw grease | Dry MeOH, stage 1 | Recycled layer | 93% acid, stage 1 | Stage 1 reactor out | Stage 1 upper layer | Stage 1 oil | Dry MeOH, stage 2 | 93% acid, stage 2 | Stage 2 reactor out | Stage 2 upper layer | Treated oil | 50% caustic | Neutral wet MeOH | Extra 30% methylate |
| From | TK-101 | TK-401 | TK-118 | TK-150 | R-110 | V-112 | V-112 | TK-401 | TK-150 | R-110 | V-112 | V-112 | TK-155 | N-117 | TK-210 |
| To | R-110 | R-110 | R-110 | R-110 | V-112 | N-117 | R-110 | R-110 | R-110 | V-112 | TK-118 | TK-119 | N-117 | TK-405 | R-301/302 |
| Per batch, lb |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Glycerides | 14614.6 | 0 | 116.078 | 0 | 14730.7 | 220.96 | 14509.7 | 0 | 0 | 14509.7 | 116.078 | 14393.6 | 0 | 220.96 | 0 |
| Insol. + unsap. | 218.4 | 0 | 1.7347 | 0 | 220.135 | 3.302 | 216.833 | 0 | 0 | 216.833 | 1.7347 | 215.098 | 0 | 3.302 | 0 |
| FFA, as oleic | 3276 | 0 | 0.6384 | 0 | 386.344 | 5.7952 | 380.549 | 0 | 0 | 79.7996 | 0.6384 | 79.1612 | 0 | 5.7952 | 0 |
| Methyl ester | 0 | 0 | 26.6394 | 0 | 3060.17 | 45.9025 | 3014.27 | 0 | 0 | 3329.92 | 26.6394 | 3303.28 | 0 | 45.9025 | 0 |
| Methanol | 0 | 5732.17 | 1698.84 | 0 | 7103.21 | 5966.69 | 1136.51 | 1729 | 0 | 2831.4 | 1698.84 | 1132.56 | 0 | 5966.69 | 56.0903 |
| Water | 91 | 0 | 45.0036 | 9.2386 | 329.607 | 296.646 | 32.9607 | 0 | 4.1097 | 56.2545 | 45.0036 | 11.2509 | 138.059 | 496.901 | 0 |
| H2SO4 | 0 | 0 | 59.2592 | 122.741 | 182 | 169.26 | 12.74 | 0 | 54.6 | 67.34 | 59.2592 | 8.0808 | 0 | 0 | 0 |
| NaOH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 138.059 | 0 | 0 |
| Na2SO4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 245.123 | 0 |
| NaOMe | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 24.0387 |
| TOTAL, lb/batch | 18200 | 5732.17 | 1948.19 | 131.979 | 26012.1 | 6708.56 | 19303.6 | 1729 | 58.7097 | 21091.3 | 1948.19 | 19143.1 | 276.118 | 6984.68 | 80.129 |
| Volume, gal/batch | 2442.95 | 871.15 | 299.722 | 8.6829 | 3691.1 | 1001.28 | 2662.56 | 262.766 | 3.8625 | 2940.87 | 299.722 | 2640.42 | 21.7415 | 1023.02 | 9.8925 |
| Density, lb/gal | 7.45 | 6.58 | 6.5 | 15.2 | 7.0473 | 6.7 | 7.25 | 6.58 | 15.2 | 7.1718 | 6.5 | 7.25 | 12.7 | 6.8275 | 8.1 |
| Temperature, °F | 115 | 75 | 100 | 75 | 140 | 130 | 130 | 75 | 75 | 140 | 130 | 130 | 75 | 110 | 75 |
| Pressure | Atm | Atm | Atm | Atm | Atm | Atm | Atm | Atm | Atm | Atm | Atm | Atm | Atm | Atm | Atm |
| Cp, Btu/lb-°F | 0.5 | 0.62 | 0.6 | 0.35 | 0.5332 | 0.62 | 0.51 | 0.62 | 0.35 | 0.5186 | 0.6 | 0.51 | 0.78 | 0.6263 | 0.6 |
| Heat, 1,000 Btu/batch | 500.5 | 53.3092 | 46.7567 | 0.6929 | 1109.52 | 291.151 | 689.138 | 16.0797 | 0.3082 | 874.988 | 81.8242 | 683.408 | 3.2306 | 218.734 | 0.7212 |
| Flow while running, gpm | 80 | 50 | 50 | 0.5789 | 80 | 50 | 80 | 50 | 0.3862 | 80 | 50 | 80 | 0.3624 | 50 | by R-301 recipe |
| Per day, lb |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Glycerides | 29229.2 | 0 | 232.155 | 0 | 29461.4 | 441.92 | 29019.4 | 0 | 0 | 29019.4 | 232.155 | 28787.3 | 0 | 441.92 | 0 |
| Insol. + unsap. | 436.8 | 0 | 3.4693 | 0 | 440.269 | 6.604 | 433.665 | 0 | 0 | 433.665 | 3.4693 | 430.196 | 0 | 6.604 | 0 |
| FFA, as oleic | 6552 | 0 | 1.2768 | 0 | 772.688 | 11.5903 | 761.097 | 0 | 0 | 159.599 | 1.2768 | 158.322 | 0 | 11.5903 | 0 |
| Methyl ester | 0 | 0 | 53.2787 | 0 | 6120.34 | 91.8051 | 6028.53 | 0 | 0 | 6659.84 | 53.2787 | 6606.56 | 0 | 91.8051 | 0 |
| Methanol | 0 | 11464.3 | 3397.68 | 0 | 14206.4 | 11933.4 | 2273.03 | 3458 | 0 | 5662.81 | 3397.68 | 2265.12 | 0 | 11933.4 | 112.181 |
| Water | 182 | 0 | 90.0071 | 18.4771 | 659.214 | 593.293 | 65.9214 | 0 | 8.2194 | 112.509 | 90.0071 | 22.5018 | 276.118 | 993.801 | 0 |
| H2SO4 | 0 | 0 | 118.518 | 245.482 | 364 | 338.52 | 25.48 | 0 | 109.2 | 134.68 | 118.518 | 16.1616 | 0 | 0 | 0 |
| NaOH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 276.118 | 0 | 0 |
| Na2SO4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 490.247 | 0 |
| NaOMe | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 48.0774 |
| TOTAL, lb/day | 36400 | 11464.3 | 3896.39 | 263.959 | 52024.3 | 13417.1 | 38607.2 | 3458 | 117.419 | 42182.5 | 3896.39 | 38286.1 | 552.235 | 13969.4 | 160.258 |
| Volume, gal/day | 4885.91 | 1742.3 | 599.445 | 17.3657 | 7382.2 | 2002.56 | 5325.13 | 525.532 | 7.725 | 5881.74 | 599.445 | 5280.85 | 43.4831 | 2046.04 | 19.7849 |
| Average over 24 h, lb/h | 1516.67 | 477.681 | 162.35 | 10.9983 | 2167.68 | 559.047 | 1608.63 | 144.083 | 4.8925 | 1757.61 | 162.35 | 1595.26 | 23.0098 | 582.056 | 6.6774 |
| Heat, 1,000 Btu/day | 1001 | 106.618 | 93.5134 | 1.3858 | 2219.05 | 582.303 | 1378.28 | 32.1594 | 0.6165 | 1749.98 | 163.648 | 1366.82 | 6.4611 | 437.468 | 1.4423 |
| Streams 1 to 5 are stage 1 charge and reaction, 6 and 7 the stage 1 split. 7 to 10 are stage 2 and 11 and 12 the stage 2 split. R-110 and V-112 do both stages in turn. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Streams 3 and 11 are the same material: 11 comes off V-112 at 130 °F, 3 is charged from TK-118 at 100 °F. The mass in = mass out, so the recycle is steady. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FFA end points are at 60 min (basis sec. 6). The 90 min plant hold takes no credit. Insolubles and unsaponifiables follow the oil. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stream 15 is outside the unit: extra methylate at R-301 per HFFA batch, on top of the normal catalyst charge. Methanol in stream 12 is credited against the R-301 methanol charge. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Heat is sensible only, above 60 °F. Reaction and mixing heats are neglected per the basis. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Charges**

| Charge quantities by stage |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| In the order Folake wants: grease, methanol, then acid with the agitator on. Every quantity follows the batch size. |   |   |   |   |   |   |   |
| Normal batch, recycle running |   |   |   |   |   |   |   |
| Step | Charge | Stream | lb | gal | min | Rate, gpm | Remarks |
| 1 | Stage 1: raw grease | 1 | 18200 | 2442.95 | 30.5369 | 80 | P-109, at 115 °F |
| 2 | Stage 1: dry methanol, make-up | 2 | 5732.17 | 871.15 | 17.423 | 50 | P-118 from TK-401. Fresh goes first |
| 3 | Stage 1: recycled stage 2 upper layer | 3 | 1948.19 | 299.722 | 5.9944 | 50 | P-114 from TK-118 |
| 4 | Stage 1: 93% acid, make-up | 4 | 131.979 | 8.6829 | 15 | 0.5789 | P-115, only with methanol in and agitator on |
| 5 | Stage 2: stage 1 oil back to R-110 | 7 | 19303.6 | 2662.56 | 33.282 | 80 | P-113, off the V-112 cone |
| 6 | Stage 2: dry methanol | 8 | 1729 | 262.766 | 5.2553 | 50 | P-118 |
| 7 | Stage 2: 93% acid | 9 | 58.7097 | 3.8625 | 10 | 0.3862 | P-115 |
| 8 | N-117: 50% caustic | 13 | 276.118 | 21.7415 | 60 | 0.3624 | P-116. Cool the layer to 110 °F first; finish on pH 7.0 to 8.5 |
| 9 | R-301: extra 30% methylate | 15 | 80.129 | 9.8925 |   |   | R-301 operators add it to the normal catalyst charge |
| Where the stage 1 methanol and acid come from |   |   |   |   |   |   |   |
|   | Item |   | Methanol, lb | H2SO4, lb (100%) |   |   |   |
|   | Required in stage 1 by the recipe |   | 7431.01 | 182 |   |   |   |
|   | Less: in the recycled layer |   | -1698.84 | -59.2592 |   |   |   |
|   | Make-up charged |   | 5732.17 | 122.741 |   |   |   |
|   | Make-up as 93% acid |   |   | 131.979 |   |   |   |
| First batch only, TK-118 empty |   |   |   |   |   |   |   |
|   | Item |   | lb | gal |   |   | Remarks |
|   | Stage 1: dry methanol, all fresh |   | 7431.01 | 1129.33 |   |   | No recycled layer yet |
|   | Stage 1: 93% acid, all fresh |   | 195.699 | 12.8749 |   |   |   |
|   | R-110 contents, stage 1 |   | 25826.7 | 3665.23 |   |   | Fits the same max fill. Stage 2 charges do not change |
| Credit at R-301, per HFFA batch |   |   |   |   |   |   |   |
|   | Methanol already in the treated oil |   | 1132.56 |   |   |   | Take this off the normal R-301 methanol charge |
|   | Methanol that comes with the extra methylate |   | 56.0903 |   |   |   | Small; take it off too if the recipe is tight |

**Sheet: Balance**

| Balance: two stages with the recycle closed at steady state |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| lb per batch. The recycle is solved directly in section 1, so there is no circular reference. Section 4 proves it closes and compares it with the bench. |   |   |   |   |   |   |   |   |   |   |
| 1. Steady-state recycle, solved |   |   |   |   |   |   |   |   |   |   |
| Glycerides in raw grease | 14614.6 | lb |   |   |   |   |   |   |   |   |
| Insolubles + unsaponifiables in | 218.4 | lb |   |   |   |   |   |   |   |   |
| FFA in | 3276 | lb |   |   |   |   |   |   |   |   |
| Water in | 91 | lb |   |   |   |   |   |   |   |   |
| Oil build-up from recycle | 1.0079 | x | Oil carried back with the stage 2 upper layer |   |   |   |   |   |   |   |
| Ester made per lb FFA reacted | 1.0496 | lb/lb |   |   |   |   |   |   |   |   |
| Glycerides in stage 1 | 14730.7 | lb |   |   |   |   |   |   |   |   |
| Insol./unsap. in stage 1 | 220.135 | lb |   |   |   |   |   |   |   |   |
| FFA + ester in stage 1, as FFA | 3302.02 | lb |   |   |   |   |   |   |   |   |
| FFA at end of stage 1 | 386.344 | lb | Gives the end-point wt% on methanol- and water-free oil |   |   |   |   |   |   |   |
| FFA at end of stage 2 | 79.7996 | lb |   |   |   |   |   |   |   |   |
| FFA reacted, stage 1 | 10.2311 | lbmol |   |   |   |   |   |   |   |   |
| FFA reacted, stage 2 | 1.0646 | lbmol |   |   |   |   |   |   |   |   |
| Methanol in stage 1, total | 7431.01 | lb |   |   |   |   |   |   |   |   |
| Methanol to stage 2, fresh | 1729 | lb |   |   |   |   |   |   |   |   |
| H2SO4 in stage 1, total | 182 | lb |   |   |   |   |   |   |   |   |
| H2SO4 to stage 2, fresh | 54.6 | lb |   |   |   |   |   |   |   |   |
| Recycled methanol | 1698.84 | lb |   |   |   |   |   |   |   |   |
| Recycled H2SO4 | 59.2592 | lb |   |   |   |   |   |   |   |   |
| Water added + made in stage 2 | 23.2937 | lb |   |   |   |   |   |   |   |   |
| Water at end of stage 1 | 329.607 | lb |   |   |   |   |   |   |   |   |
| Recycled water | 45.0036 | lb |   |   |   |   |   |   |   |   |
| 2. Stage 1 |   |   |   |   |   |   |   |   |   |   |
| Component | Raw grease | Dry methanol | Recycled layer | 93% acid | Total in | Reaction | End of reaction | To upper, % | Upper layer | Lower layer |
| Glycerides | 14614.6 | 0 | 116.078 | 0 | 14730.7 | 0 | 14730.7 | 0.015 | 220.96 | 14509.7 |
| Insol. + unsap. | 218.4 | 0 | 1.7347 | 0 | 220.135 | 0 | 220.135 | 0.015 | 3.302 | 216.833 |
| FFA, as oleic | 3276 | 0 | 0.6384 | 0 | 3276.64 | -2890.29 | 386.344 | 0.015 | 5.7952 | 380.549 |
| Methyl ester | 0 | 0 | 26.6394 | 0 | 26.6394 | 3033.53 | 3060.17 | 0.015 | 45.9025 | 3014.27 |
| Methanol | 0 | 5732.17 | 1698.84 | 0 | 7431.01 | -327.805 | 7103.21 | 0.84 | 5966.69 | 1136.51 |
| Water | 91 | 0 | 45.0036 | 9.2386 | 145.242 | 184.365 | 329.607 | 0.9 | 296.646 | 32.9607 |
| H2SO4 | 0 | 0 | 59.2592 | 122.741 | 182 | 0 | 182 | 0.93 | 169.26 | 12.74 |
| TOTAL | 18200 | 5732.17 | 1948.19 | 131.979 | 26012.3 | -0.2046 | 26012.1 |   | 6708.56 | 19303.6 |
| 3. Stage 2 |   |   |   |   |   |   |   |   |   |   |
| Component | Stage 1 oil | Dry methanol | 93% acid | Total in | Reaction | End of reaction | To upper, % | Upper layer | Lower layer |   |
| Glycerides | 14509.7 | 0 | 0 | 14509.7 | 0 | 14509.7 | 0.008 | 116.078 | 14393.6 |   |
| Insol. + unsap. | 216.833 | 0 | 0 | 216.833 | 0 | 216.833 | 0.008 | 1.7347 | 215.098 |   |
| FFA, as oleic | 380.549 | 0 | 0 | 380.549 | -300.749 | 79.7996 | 0.008 | 0.6384 | 79.1612 |   |
| Methyl ester | 3014.27 | 0 | 0 | 3014.27 | 315.654 | 3329.92 | 0.008 | 26.6394 | 3303.28 |   |
| Methanol | 1136.51 | 1729 | 0 | 2865.51 | -34.1097 | 2831.4 | 0.6 | 1698.84 | 1132.56 |   |
| Water | 32.9607 | 0 | 4.1097 | 37.0704 | 19.1841 | 56.2545 | 0.8 | 45.0036 | 11.2509 |   |
| H2SO4 | 12.74 | 0 | 54.6 | 67.34 | 0 | 67.34 | 0.88 | 59.2592 | 8.0808 |   |
| TOTAL | 19303.6 | 1729 | 58.7097 | 21091.3 | -0.0213 | 21091.3 |   | 1948.19 | 19143.1 |   |
| 4. Does it close, and does it match the bench? |   |   |   |   |   |   |   |   |   |   |
| Item | Model | Compare with | Difference | Unit |   |   |   |   |   |   |
| Stage 2 upper layer made vs. recycle assumed | 1948.19 | 1948.19 | 0 | lb | Must be zero: recycle is at steady state |   |   |   |   |   |
| same, largest single component | 1698.84 | 1698.84 | 0 | lb |   |   |   |   |   |   |
| Unit in vs. out, whole Area 110 | 25851.9 | 25851.6 | 0.2259 | lb | Only the rounding in the basis molecular weights (0.02 lb per lbmol) |   |   |   |   |   |
| Stage 1 upper layer, scaled to 500 g | 184.301 | 184.267 | 0.0344 | g | Run 7C, average of cycles 4 to 6 |   |   |   |   |   |
| Stage 1 lower layer | 530.318 | 529.967 | 0.3515 | g |   |   |   |   |   |   |
| Stage 2 upper layer | 53.5218 | 53.4667 | 0.0552 | g |   |   |   |   |   |   |
| Stage 2 lower layer | 525.909 | 525.7 | 0.2086 | g |   |   |   |   |   |   |
| 5. Neutralizing |   |   |   |   |   |   |   |   |   |   |
| NaOH to neutralize stage 1 upper layer | 138.059 | lb | 2 NaOH per H2SO4. Trim on pH to 7.0 to 8.5; FFA in the layer could take up to 1 lb more |   |   |   |   |   |   |   |
| 50% caustic | 276.118 | lb |   |   |   |   |   |   |   |   |
| Na2SO4 made | 245.123 | lb | Barely soluble at this methanol strength; all of it is counted as suspended solids |   |   |   |   |   |   |   |
| Water with the caustic + made | 200.254 | lb |   |   |   |   |   |   |   |   |
| Extra NaOMe in R-301 for the acid left in the oil | 8.9014 | lb | 2 NaOMe per H2SO4 |   |   |   |   |   |   |   |

… (2 more rows in the original file)

**Sheet: Heat**

| Heat duties and heat-up times |   |   |   |   |
|---|---|---|---|---|
| R-110 on 190 °F hot water (the number Folake asked for), V-112 and N-117. |   |   |   |   |
| R-110 heat-up to reaction temperature |   |   |   |   |
|   | Stage 1 | Stage 2 | Unit | How |
| Mass heated | 26012.1 | 21091.3 | lb |   |
| M x Cp | 13869.1 | 10937.4 | Btu/°F |   |
| Mixed temperature after charging | 103.353 | 124.506 | °F | Heat in the charges, no mixing heat |
| Heat to add | 508266 | 169463 | Btu |   |
| Volume in R-110 | 3691.1 | 2940.87 | gal |   |
| Wetted jacket area | 268.377 | 221.452 | ft² | Interpolated in the survey table |
| Duty at the start (peak) | 930167 | 580151 | Btu/h | U A (190 - start temperature) |
| Heat-up time | 42.6204 | 19.9978 | min | Batch heating, hot water held at 190 °F, no heat loss |
| Heat balance by vessel, 1,000 Btu per batch above 60 °F |   |   |   |   |
| Vessel | Streams in | Streams out | Added (removed) | Remarks |
| R-110, stage 1 | 601.259 | 1109.52 | 508.266 | Hot water jacket |
| V-112, stage 1 | 1109.52 | 980.289 | -129.235 | Cools from 140 to 130 °F on its own while transferring and settling |
| R-110, stage 2 | 705.526 | 874.988 | 169.463 | Hot water jacket |
| V-112, stage 2 | 874.988 | 765.232 | -109.756 | As stage 1 |
| TK-118 | 81.8242 | 46.7567 | -35.0675 | Cools from 130 to 100 °F while held |
| N-117 | 294.382 | 218.734 | -75.6481 | Cooling coil, sensible only. Neutralization heat is extra, below |
| N-117: cool first, then caustic |   |   |   |   |
| Upper layer M x Cp | 4159.31 |   | Btu/°F |   |
| Neutralization heat | 108721 |   | Btu | Estimate; outside the basis convention, shown because it matters here |
| Temperature if caustic goes in at 130 °F with no cooling | 152.145 |   | °F | Compare with methanol boiling at 148 °F. This is why the order is cool, then dose |
| Time to cool the layer to 110 °F | 38.4258 |   | min | Coil, 60 ft², tower water |
| Coil duty available while dosing at 110 °F | 97200 |   | Btu | Over the caustic addition time |
| Temperature at the end of dosing | 110.91 |   | °F | Any heat the coil does not take stays in the batch (stated high: the coil works harder as it warms) |
| Peak tower water | 33.84 |   | gpm | 10 °F rise. 120 gpm is spare |

**Sheet: Equipment**

| Equipment list |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Reuse from the April 3 idle survey, what to buy, and what stays on the list and why. Duties are live. |   |   |   |   |   |   |
| Reuse: vessels and exchanger |   |   |   |   |   |   |
| Tag | Area 110 duty | Material | Needs, gal | Max fill, gal | Used | Why this one, and what it needs |
| R-110 | Esterifier, both stages | Glass-lined steel | 3691.1 | 4000 | 0.9228 | Zero attack on the coupon, jacketed and agitated, vacuum rated. Confirm the motor nameplate suits Class I, Div 2. Relief sizing to be checked for methanol. |
| V-112 | Settler, both stages | 316L, 60° cone | 3691.1 | 4675 | 0.7895 | 2.1 mil/yr on 316L in the stage 1 upper layer. Sight glasses for the interface. Good for only 2 in. WC, so the nitrogen pad and vent must be low pressure. |
| N-117 | Neutralizer | 316L, agitated, coil | 1023.02 | 1600 | 0.6394 | Coil is needed: caustic into a 130 °F layer without cooling would boil methanol (Heat sheet). New gaskets, PTFE. Needs a pH probe nozzle. |
| TK-118 | Stage 2 upper layer hold | 316L | 599.445 | 637.5 | 0.9403 | Need shown is two layers. No jacket, so it cools toward 100 °F as the basis assumes. |
| TK-119 | Treated oil day tank | 316L, coil, 5 hp mixer | 5280.85 | 5400 | 0.9779 | Need shown is two batches. The oil still carries a little acid and methanol, so no carbon steel. 60 ft from R-301. Good for 2 in. WC only. |
| E-111 | Vent condenser on the Area 110 vent header | 316L, 65 ft² |   |   |   | Chilled water, shell side. Filling R-110 at 80 gpm pushes out roughly 40 lb/h of methanol vapor, under 2 tons of the 12 spare. Will not hold a boil-up on full jacket: see HAZOP items. |
| Reuse: pumps |   |   |   |   |   |   |
| Tag | Area 110 duty | Material | Duty, gpm | Rated, gpm | Used | Remarks |
| P-109 | Grease, TK-101 to R-110 (stream 1) | Cast iron gear | 80 | 80 | 1 | Already installed at TK-101. Grease only, no acid or methanol. |
| P-118 | Dry methanol, TK-401 to R-110 (2, 8) | 316 SS, mag drive | 50 | 50 | 1 | From the spare 2 in. nozzle on TK-401. P-401 has no room for a second user. Runs at its full rating; check 45 ft of head against the pipe run. |
| P-110 | R-110 to V-112, both stages (5, 10) | Alloy 20, mag drive | 80 | 80 | 1 | The one Alloy 20 pump goes on the hottest acid duty. |
| P-113 | Out of V-112: oil and upper layers (6, 7, 11, 12) | 316 SS, mag drive | 80 | 80 | 1 | One pump, four destinations, never two at once. Clear the line to N-117 after the stage 1 upper layer so acid water does not follow the treated oil. |
| P-114 | Recycled layer, TK-118 to R-110 (3) | 316 SS, mag drive | 50 | 80 | 0.625 | Throttle to 50 gpm. Its own pump, so acid layer has no way back to TK-401. |
| Buy |   |   |   |   |   |   |
| Tag | Duty | Material | Duty | Size to | Unit | Remarks |
| P-115 | 93% acid metering, TK-150 to R-110 (4, 9) | Alloy 20 or PTFE head | 0.5789 | 1 | gpm | Diaphragm, with totalizer or draw-down pot. Batch quantities under 10 gal, so metering accuracy matters more than rate. |
| P-116 | 50% caustic metering, TK-155 to N-117 (13) | 316 SS head | 0.3624 | 1 | gpm | Diaphragm, trimmed by the N-117 pH controller. Keep the line above 60 °F. |
| P-117 | Neutral wet methanol, N-117 to TK-405 (14) | 316 SS / PTFE | 50 | 50 | gpm | Metal air diaphragm, conductive and grounded for Div 2. The stream carries about 3.5% salt crystals, which a mag drive will not like, and P-121 is ruled out for Div 2 methanol. |
| P-119 | Treated oil, TK-119 to R-301/R-302 | 316 SS, mag drive | 80 | 80 | gpm | About 60 ft head. Sits on the scope line: nothing in stock for it and it is not in the basis. Price it unless an existing pump can do this. |
| AT-117 | pH loop on N-117 |   |   |   |   | Probe, transmitter, interlock on discharge: no pump-out to TK-405 outside pH 7.0 to 8.5. |
| TV-110 | Hot water control + independent high temp. shutoff, R-110 |   |   |   |   | 190 °F water against methanol boiling at 148 °F. Shutoff around 145 °F; final setting from the HAZOP. Same question on the TK-119 coil. |
| FQ-1 to 4 | Batch totalizers: grease, dry methanol, recycled layer, acid |   |   |   |   | Coriolis or mag as suits. Also high level on R-110, V-112, N-117, TK-118, TK-119. |
| N2 / vents | Low-pressure nitrogen regulators, conservation vents, flame arresters |   |   |   |   | Five vessels. V-112 and TK-119 set the pressure at 2 in. WC. |
| MCC | Motor starters, about 8 | 480 V |   | 8 | starters | Two spare buckets in MCC-2B. Motors: R-110, N-117 and TK-119 mixers, P-110, P-113, P-114, P-118, P-119, plus the two small metering pumps. Needs a new section or a local panel. |
| Piping | 316L process lines; Alloy 20 or PTFE-lined acid line |   |   |   |   | No carbon steel anywhere acid meets methanol, including the treated oil line to R-301. |
| Looked at, not used |   |   |   |   |   |   |
| Tag | What it is | Material |   |   |   | Why not |
| R-106 | 6,000 gal reactor | Carbon steel |   |   |   | 160 mil/yr in the stage 1 upper layer, and already pitted. |
| V-114 | 7,500 gal settler | Carbon steel |   |   |   | Same attack. A second settler would not help anyway: R-110 sets the pace. |
| TK-122 | 3,000 gal tank | 304L |   |   |   | 14 mil/yr. |
| TK-116 | 1,500 gal tank | HDPE |   |   |   | UV cracked, 120 °F limit, plastic in methanol service. |
| E-108 | Plate exchanger | 316 / EPDM |   |   |   | Gaskets not for oil. Not needed, the jacket heats in time. |
| P-121 | Air diaphragm pump | PP / PTFE |   |   |   | Not for Div 2 methanol service. |
| FP-12 | Filter press | PP |   |   |   | Open press, missing plates, no duty here. |
| C-105 | Packed column | Carbon steel |   |   |   | Sold. |
| New tags (P-115, P-116, P-117, P-119, AT-117, TV-110, FQ-1 to 4) are proposed, please check them against the plant register. |   |   |   |   |   |   |

**Sheet: Tie-ins**

| Tie-ins to the existing plant |   |   |   |   |
|---|---|---|---|---|
| Numbers are the TI flags on PFD-2-110. Nitrogen (TI-11) is in note 6 there; power (TI-12) is not drawn. |   |   |   |   |
| No. | Tag | Where | Stream | Remarks |
| TI-1 | TK-101 / P-109 | P-109 discharge | 1 | Existing installed spare used for charging |
| TI-2 | TK-401 | Spare 2 in. nozzle, bottom outlet | 2, 8 | New line to P-118, independent of P-401. Check valve toward the tank |
| TI-3 | TK-150 | Spare outlet valve | 4, 9 | To P-115 |
| TI-4 | TK-155 | Spare outlet valve | 13 | To P-116 |
| TI-5 | TK-405 | Wet methanol inlet | 14 | pH 7.0 to 8.5, under 5 wt% solids. Tank is agitated |
| TI-6 | R-301 / R-302 | Oil charge line | 12 | From TK-119 through P-119. Wetted parts see acid methanol until methylate is in; confirm R-301/R-302 material |
| TI-7 | VH-2 | Flange at column line D4 | vents | Through E-111. Nitrogen-swept methanol vapor to the thermal oxidizer |
| TI-8 | HW-2 | Hot water supply and return | utility | R-110 jacket and TK-119 coil |
| TI-9 | Tower water | Supply and return | utility | N-117 coil |
| TI-10 | Chilled water | Supply and return | utility | E-111 |
| TI-11 | Nitrogen | 60 psig header | utility | 20 scfm spare covers about 150 gpm of pumping out at once |
| TI-12 | MCC-2B | 480 V | power | Two spare buckets; not enough, see Equipment |

**Sheet: Checks**

| Checks against every limit |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Look here first when the batch size changes. WATCH = we lose some convenience; OVER or SHORT = it does not work. Max batch is the size at which that limit is reached. |   |   |   |   |   |   |   |
| Check | Value | Limit | Unit | Used | Status | Max batch, lb | Remarks |
| R-110 fill, stage 1 | 3691.1 | 4000 | gal | 0.9228 | OK | 19723.1 | Hard limit on batch size |
| R-110 fill, stage 2 | 2940.87 | 4000 | gal | 0.7352 | OK | 24754.6 |   |
| V-112 fill, stage 1 | 3691.1 | 4675 | gal | 0.7895 | OK | 23051.4 | Hot volume from R-110 |
| N-117 fill, with caustic | 1023.02 | 1600 | gal | 0.6394 | OK | 28464.8 | One batch at a time |
| TK-118, one recycled layer | 299.722 | 637.5 | gal | 0.4702 | OK | 38710.8 |   |
| TK-118, two layers | 599.445 | 637.5 | gal | 0.9403 | OK | 19355.4 | Lets us stay one layer ahead of the next batch |
| TK-119, one batch of treated oil | 2640.42 | 5400 | gal | 0.489 | OK | 37221.3 |   |
| TK-119, two batches of treated oil | 5280.85 | 5400 | gal | 0.9779 | OK | 18610.6 | Wanted, not needed: lets a batch land before R-301 has taken the last one |
| R-301 charge: treated oil, methanol, methylate | 2969.77 | 3500 | gal | 0.8485 | OK | 21449.4 | Estimate. Methanol and catalyst per lb of glycerides as on PFD-2-301, less the methanol credit |
| Treated oil FFA, methanol- and water-free | 0.0044 | 0.005 | wt% | 0.88 | OK |   | Bench end point. Cycles 4 to 6 ran 0.43 to 0.45% |
| Treated oil water | 0.0006 | 0.001 | wt% | 0.5877 | OK |   | So no dryer or stripper |
| Suspended salt to TK-405 | 0.0351 | 0.05 | wt% | 0.7019 | OK |   |   |
| C-401 feed | 1512.06 | 1700 | lb/h | 0.8894 | OK | 24076.7 | Base line full plus Area 110 |
| Extra steam at C-401 | 847.454 | 2000 | lb/h | 0.4237 | OK |   |   |
| C-401 bottoms to OWS-409 | 3.9476 | 15 | gpm | 0.2632 | OK |   |   |
| Hot water at the start of stage 1 heat-up | 930167 | 1200000 | Btu/h | 0.7751 | OK |   | TK-119 coil must ride on what is left |
| Tower water, N-117 coil | 33.84 | 120 | gpm | 0.282 | OK |   |   |
| R-110 time per batch | 603.01 | 720 | min | 0.8375 | OK |   | See Cycle |
| V-112 time per batch | 540.434 | 720 | min | 0.7506 | OK |   |   |
| Grease processed | 12.012 | 12 | MM lb/yr | 1.001 | OK |   | A minimum, not a maximum |
| Recycled layer ready ahead of need | 5.9507 | 0 | min |   | OK |   | Fresh methanol goes in first to buy this. Below zero, work one layer ahead from TK-118 |

**Sheet: C-401**

| Can C-401 swallow it? |   |   |   |
|---|---|---|---|
| Short answer in the first line. |   |   |   |
| Yes. C-401 would run at 1,512 lb/h against a rating of 1,700 lb/h (89%), with the base line full and two HFFA batches a day. |   |   |   |
|   | Value | Unit | How |
| Base line, all six R-301/R-302 slots full | 930 | lb/h | Already includes what the two HFFA batches put in from the base line, so nothing is counted twice |
| Area 110, stream 14, averaged over 24 h | 582.056 | lb/h | Neutralized stage 1 upper layer incl. caustic water and salt |
| Total feed to C-401 | 1512.06 | lb/h |   |
| Room left under the rating | 187.944 | lb/h | Thin for catching up: see next two lines |
| C-401 hours to work off one hour of downtime | 8.0453 | h | At full rate, with the plant still running |
| Hours TK-405 can take all feed with C-401 down, from empty | 36.1231 | h | 8,000 gal full tank, density of stream 14 used for both; less whatever is in the tank |
| Largest batch C-401 could take at this many batches a day | 24076.7 | lb | R-110 runs out of volume first, see Checks |
| Extra steam over today | 847.454 | lb/h | Above the 620 lb/h load the spare steam figure already allows for. 2,000 lb/h is spare |
| Column bottoms to OWS-409 | 3.9476 | gpm | Feed + open steam less recovered methanol. Base-line methanol share from PFD-2-301, stream 7. Capacity 15 gpm |
| Suspended salt in stream 14 | 0.0351 | wt% | TK-405 takes up to 5%. All Na2SO4 counted as solid |
| Na2SO4 to wastewater | 490.247 | lb/day | New load in the bottoms, worth a word with whoever holds the discharge permit |
| Oil to OWS-409, skimmed to render | 551.92 | lb/day | Yield loss to this unit |
| Methanol around the unit, lb per day |   |   |   |
| Drawn from TK-401, streams 2 + 8 | 14922.3 | lb/day |   |
| Recovered by C-401 from stream 14 | 11754.4 | lb/day | 98.5%, returns to TK-401 |
| Credited at R-301 in the treated oil | 2265.12 | lb/day |   |
| Consumed and lost | 902.831 | lb/day | Ester made plus the 1.5% C-401 does not recover |

**Sheet: Cycle**

| Batch cycle, step by step |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Minutes are calculated from volumes and rates. The Gantt and Hourly sheets draw these as an ordinary day. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Step | Where | Pump | gal | gpm | min | Start, min | Finish, min | Batch A start | Batch B start | Operator (1 = yes) | from, min | R-110 status | from, min | V-112 status |
| 1 | St 1 grease in | R-110 | P-109 | 2442.95 | 80 | 30.5369 | 0 | 30.5369 | 06:00 | 18:00 | 1 | 0 | Charging grease | 221.575 | Filling, stage 1 |
| 2 | St 1 fresh methanol in | R-110 | P-118 | 871.15 | 50 | 17.423 | 30.5369 | 47.9599 | 06:30 | 18:30 | 1 | 30.5369 | Fresh methanol in | 267.714 | Settling, stage 1 |
| 3 | St 1 recycled layer in | R-110 | P-114 | 299.722 | 50 | 5.9944 | 47.9599 | 53.9544 | 06:47 | 18:47 | 1 | 47.9599 | Recycled layer in | 387.714 | Oil back to R-110 |
| 4 | St 1 acid in | R-110 | P-115 |   |   | 15 | 53.9544 | 68.9544 | 06:53 | 18:53 | 1 | 53.9544 | Acid in, stage 1 | 420.995 | Upper layer to N-117 |
| 5 | St 1 heat to 140 °F | R-110 |   |   |   | 42.6204 | 68.9544 | 111.575 | 07:08 | 19:08 | 0 | 68.9544 | Heating, stage 1 | 441.021 | Empty, waiting on stage 2 |
| 6 | St 1 hold | R-110 |   |   |   | 90 | 111.575 | 201.575 | 07:51 | 19:51 | 0 | 111.575 | Hold, stage 1 | 566.249 | Filling, stage 2 |
| 7 | St 1 sample, lab release | R-110 |   |   |   | 20 | 201.575 | 221.575 | 09:21 | 21:21 | 1 | 201.575 | Sample, stage 1 | 603.01 | Settling, stage 2 |
| 8 | St 1 transfer to V-112 | R-110, V-112 | P-110 | 3691.1 | 80 | 46.1387 | 221.575 | 267.714 | 09:41 | 21:41 | 1 | 221.575 | Emptying to V-112 | 723.01 | Treated oil to TK-119 |
| 9 | St 1 settle | V-112 |   |   |   | 120 | 267.714 | 387.714 | 10:27 | 22:27 | 0 | 267.714 | Empty, V-112 settling | 756.015 | Upper layer to TK-118 |
| 10 | St 1 oil back to R-110 | V-112, R-110 | P-113 | 2662.56 | 80 | 33.282 | 387.714 | 420.995 | 12:27 | 00:27 | 1 | 387.714 | Stage 1 oil coming back | 762.009 | Clear |
| 11 | St 1 upper layer to N-117 | V-112, N-117 | P-113 | 1001.28 | 50 | 20.0256 | 420.995 | 441.021 | 13:00 | 01:00 | 1 | 420.995 | Methanol in, stage 2 |   |   |
| 12 | St 2 methanol in | R-110 | P-118 | 262.766 | 50 | 5.2553 | 420.995 | 426.251 | 13:00 | 01:00 | 1 | 426.251 | Acid in, stage 2 |   |   |
| 13 | St 2 acid in | R-110 | P-115 |   |   | 10 | 426.251 | 436.251 | 13:06 | 01:06 | 1 | 436.251 | Heating, stage 2 |   |   |
| 14 | St 2 heat to 140 °F | R-110 |   |   |   | 19.9978 | 436.251 | 456.249 | 13:16 | 01:16 | 0 | 456.249 | Hold, stage 2 |   |   |
| 15 | St 2 hold | R-110 |   |   |   | 90 | 456.249 | 546.249 | 13:36 | 01:36 | 0 | 546.249 | Sample, stage 2 |   |   |
| 16 | St 2 sample, lab release | R-110 |   |   |   | 20 | 546.249 | 566.249 | 15:06 | 03:06 | 1 | 566.249 | Emptying to V-112 |   |   |
| 17 | St 2 transfer to V-112 | R-110, V-112 | P-110 | 2940.87 | 80 | 36.7609 | 566.249 | 603.01 | 15:26 | 03:26 | 1 | 603.01 | Free |   |   |
| 18 | St 2 settle | V-112 |   |   |   | 120 | 603.01 | 723.01 | 16:03 | 04:03 | 0 |   |   |   |   |
| 19 | Treated oil to TK-119 | V-112 | P-113 | 2640.42 | 80 | 33.0053 | 723.01 | 756.015 | 18:03 | 06:03 | 1 |   |   |   |   |
| 20 | St 2 upper layer to TK-118 | V-112 | P-113 | 299.722 | 50 | 5.9944 | 756.015 | 762.009 | 18:36 | 06:36 | 1 |   |   |   |   |
| 21 | N-117 cool to 110 °F | N-117 |   |   |   | 38.4258 | 441.021 | 479.447 | 13:21 | 01:21 | 0 |   |   |   |   |
| 22 | N-117 caustic in | N-117 | P-116 |   |   | 60 | 479.447 | 539.447 | 13:59 | 01:59 | 1 |   |   |   |   |
| 23 | N-117 pH check, release | N-117 |   |   |   | 20 | 539.447 | 559.447 | 14:59 | 02:59 | 1 |   |   |   |   |
| 24 | N-117 pump to TK-405 | N-117 | P-117 | 1023.02 | 50 | 20.4604 | 559.447 | 579.907 | 15:19 | 03:19 | 1 |   |   |   |   |
| Does two a day fit? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Time between batch starts |   |   |   |   |   | 720 | min | 24 h over the batches per day |   |   |   |   |   |   |   |
| R-110 tied up per batch |   |   |   |   |   | 603.01 | min | First grease in to last drop out to V-112. This sets the cycle |   |   |   |   |   |   |   |
| R-110 slack per batch |   |   |   |   |   | 116.99 | min | For cleaning, a retest or a longer hold |   |   |   |   |   |   |   |
| V-112 tied up per batch |   |   |   |   |   | 540.434 | min | From stage 1 transfer until the stage 2 upper layer is out |   |   |   |   |   |   |   |
| One batch start to finish, V-112 clear |   |   |   |   |   | 762.009 | min | Longer than 12 h, so batches overlap, as Folake allowed |   |   |   |   |   |   |   |
| Next batch starts before V-112 is clear by |   |   |   |   |   | 42.0092 | min | Overlap; the new batch is still charging grease and fresh methanol |   |   |   |   |   |   |   |
| V-112 clear before the next batch needs it by |   |   |   |   |   | 179.565 | min |   |   |   |   |   |   |   |   |
| Recycled layer ready before the next batch needs it by |   |   |   |   |   | 5.9507 | min | Tight with fresh methanol first. Keep one layer ahead in TK-118 (it holds two) and the wait goes away |   |   |   |   |   |   |   |
| Most batches R-110 could do in a day |   |   |   |   |   | 2.388 | 1/d | Two fit, three do not |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Hourly**

| Two batches a day, hour by hour |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Ordinary day at steady state, batch A and batch B. Times move with the inputs. |   |   |   |   |   |   |
| Hour | R-110 at the top of the hour | V-112 at the top of the hour | N-117 at the top of the hour | Batch A: starts this hour | Batch B: starts this hour | Operator, min |
| 06:00 | Charging grease (A) | Settling, stage 2 (B) | Empty | St 1 grease in. St 1 fresh methanol in. St 1 recycled layer in. St 1 acid in. | Treated oil to TK-119. St 2 upper layer to TK-118. | 98.9997 |
| 07:00 | Acid in, stage 1 (A) | Clear | Empty | St 1 heat to 140 °F. St 1 hold. |   | 8.9544 |
| 08:00 | Hold, stage 1 (A) | Clear | Empty |   |   | 0 |
| 09:00 | Hold, stage 1 (A) | Clear | Empty | St 1 sample, lab release. St 1 transfer to V-112. |   | 38.4253 |
| 10:00 | Emptying to V-112 (A) | Filling, stage 1 (A) | Empty | St 1 settle. |   | 27.7135 |
| 11:00 | Empty, V-112 settling (A) | Settling, stage 1 (A) | Empty |   |   | 0 |
| 12:00 | Empty, V-112 settling (A) | Settling, stage 1 (A) | Empty | St 1 oil back to R-110. |   | 32.2865 |
| 13:00 | Stage 1 oil coming back (A) | Oil back to R-110 (A) | Empty | St 1 upper layer to N-117. St 2 methanol in. St 2 acid in. St 2 heat to 140 °F. St 2 hold. N-117 cool to 110 °F. N-117 caustic in. |   | 36.8295 |
| 14:00 | Hold, stage 2 (A) | Empty, waiting on stage 2 (A) | Caustic in (A) | N-117 pH check, release. |   | 60 |
| 15:00 | Hold, stage 2 (A) | Empty, waiting on stage 2 (A) | pH check (A) | St 2 sample, lab release. St 2 transfer to V-112. N-117 pump to TK-405. |   | 93.6586 |
| 16:00 | Emptying to V-112 (A) | Filling, stage 2 (A) | Empty | St 2 settle. |   | 3.0095 |
| 17:00 | Free | Settling, stage 2 (A) | Empty |   |   | 0 |
| 18:00 | Charging grease (B) | Settling, stage 2 (A) | Empty | Treated oil to TK-119. St 2 upper layer to TK-118. | St 1 grease in. St 1 fresh methanol in. St 1 recycled layer in. St 1 acid in. | 98.9997 |
| 19:00 | Acid in, stage 1 (B) | Clear | Empty |   | St 1 heat to 140 °F. St 1 hold. | 8.9544 |
| 20:00 | Hold, stage 1 (B) | Clear | Empty |   |   | 0 |
| 21:00 | Hold, stage 1 (B) | Clear | Empty |   | St 1 sample, lab release. St 1 transfer to V-112. | 38.4253 |
| 22:00 | Emptying to V-112 (B) | Filling, stage 1 (B) | Empty |   | St 1 settle. | 27.7135 |
| 23:00 | Empty, V-112 settling (B) | Settling, stage 1 (B) | Empty |   |   | 0 |
| 00:00 | Empty, V-112 settling (B) | Settling, stage 1 (B) | Empty |   | St 1 oil back to R-110. | 32.2865 |
| 01:00 | Stage 1 oil coming back (B) | Oil back to R-110 (B) | Empty |   | St 1 upper layer to N-117. St 2 methanol in. St 2 acid in. St 2 heat to 140 °F. St 2 hold. N-117 cool to 110 °F. N-117 caustic in. | 36.8295 |
| 02:00 | Hold, stage 2 (B) | Empty, waiting on stage 2 (B) | Caustic in (B) |   | N-117 pH check, release. | 60 |
| 03:00 | Hold, stage 2 (B) | Empty, waiting on stage 2 (B) | pH check (B) |   | St 2 sample, lab release. St 2 transfer to V-112. N-117 pump to TK-405. | 93.6586 |
| 04:00 | Emptying to V-112 (B) | Filling, stage 2 (B) | Empty |   | St 2 settle. | 3.0095 |
| 05:00 | Free | Settling, stage 2 (B) | Empty |   |   | 0 |
| Day |   |   |   |   | Operator minutes in the day | 799.754 |
| Operator minutes count charges, acid, caustic, sampling, transfers and layer draws as attended; heating, holds and settling as rounds only. That flag is my assumption, step by step, in column L of the Cycle sheet. Over 60 means two jobs run at once in that hour. |   |   |   |   |   |   |
| Samples go to the lab at 09:21 and 15:06 (batch A) and 21:21 and 03:06 (batch B), so somebody has to be able to titrate around the clock. (A) or (B) after a status shows whose batch is in the vessel. |   |   |   |   |   |   |

… (1 more sheets in the original file: Gantt)

## PFD-2-110\_RevA\_HFFA\_Esterification.pdf

[Open the file](output/PFD-2-110_RevA_HFFA_Esterification.pdf) · PDF, 12 KB

```
TK-101
Raw HFFA grease
115 °F (existing)
P-109
1
TI-1
TK-401
Dry methanol, 75 °F
15,000 gal (existing)
P-118
2
8
TI-2
TK-150
93% H2SO4
(existing)
P-115
new
4
9
TI-3
M
R-110  Esterifier
Glass-lined, stages 1 and 2 in turn
140 °F, atm, 90 min hold each stage
3,691 gal in stage 1, 4,000 max
Heat-up 43 min stage 1, 20 min stage 2
TI-8
Hot water
190 °F, HW-2
P-110
5
10
E-111
Vent condenser, 65 ft²
Chilled water, 45 °F
TI-10
Condensate
upper: MeOH,
water, acid
lower: oil
V-112  Settler
316L, stages 1 and 2 in turn
130 °F, atm, 2 h settle each
Oil off the cone first
P-113
12
7
6
11
Stage 1 oil, back for stage 2
Stage 2 upper layer
Treated oil
Stage 1
upper layer
TK-118
Recycled layer hold, 316L
100 °F, 750 gal, holds two layers
to vent header
P-114
3
TK-155
50% caustic (existing)
P-116
new
13
TI-4
M
N-117  Neutralizer
Cool to 110 °F, then caustic
pH 7.0 to 8.5, atm, 316L
1,023 gal, 1,600 max
Tower water, 78 °F, to coil
TI-9
to vent header
P-117
new
14
TI-5
TK-405
Wet methanol, agitated
(existing)
To P-405 and C-401,
PFD-2-301
TK-119
Treated oil day tank, 316L
130 °F, 6,000 gal, coil on HW-2
0.44% FFA, 0.06% water
to vent header
P-119
new
TI-6
R-301 / R-302
One charge per batch
(existing)
PFD-2-301
TK-210
30% Na methylate
(existing)
P-210
15
Extra per HFFA batch, on top
of normal catalyst charge
VH-2 to thermal oxidizer,
column line D4
TI-7
STREAM TABLE, lb per batch (HFFA grease, 18,200 lb charge, two batches a day, steady recycle)
Stream
Service
1
Raw
grease
2
Dry MeOH
stage 1
3
Recycled
layer
4
93% acid
stage 1
5
Reactor
out, st. 1
6
St. 1 upper
layer
7
Stage 1
oil
8
Dry MeOH
stage 2
9
93% acid
stage 2
10
Reactor
out, st. 2
11
St. 2 upper
layer
12
Treated
oil
13
50%
caustic
14
Neutral
wet MeOH
15
Extra 30%
methylate
Glycerides
14,615
-
116
-
14,731
221
14,510
-
-
14,510
116
14,394
-
221
-
Insol. + unsap.
218
-
1.7
-
220
3.3
217
-
-
217
1.7
215
-
3.3
-
FFA, as oleic
3,276
-
0.6
-
386
5.8
381
-
-
79.8
0.6
79.2
-
5.8
-
Methyl ester
-
-
26.6
-
3,060
45.9
3,014
-
-
3,330
26.6
3,303
-
45.9
-
Methanol
-
5,732
1,699
-
7,103
5,967
1,137
1,729
-
2,831
1,699
1,133
-
5,967
56.1
Water
91.0
-
45.0
9.2
330
297
33.0
-
4.1
56.3
45.0
11.3
138
497
-
H2SO4
-
-
59.3
123
182
169
12.7
-
54.6
67.3
59.3
8.1
-
-
-
NaOH
-
-
-
-
-
-
-
-
-
-
-
-
138
-
-
Na2SO4
-
-
-
-
-
-
-
-
-
-
-
-
-
245
-
NaOMe
-
-
-
-
-
-
-
-
-
-
-
-
-
-
24.0
TOTAL, lb/batch
18,200
5,732
1,948
132
26,012
6,709
19,304
1,729
58.7
21,091
1,948
19,143
276
6,985
80.1
lb/day
36,400
11,464
3,896
264
52,024
13,417
38,607
3,458
117
42,183
3,896
38,286
552
13,969
160
gal/batch
2,443
871
300
8.7
3,691
1,001
2,663
263
3.9
2,941
300
2,640
21.7
1,023
9.9
Temperature, °F
115
75
100
75
140
130
130
75
75
140
130
130
75
110
75
NOTES
1. Basis PDB-26-04 Rev B, bench Run 7C. Balance: Area 110 workbook, Rev A. Totals may be off by 1 from rounding.
2. One reactor and one settler do both stages. Streams 1 to 6 are stage 1, 7 to 12 stage 2. R-110 is tied up 10.1 h a batch.
3. Charge order: grease, fresh methanol, recycled layer, then acid. No acid before methanol; agitator on.
4. Stream 11 is held in TK-118 and charged to the next batch as stream 3.
5. Cool N-117 to 110 °F before caustic. Stream 14 carries 3.5 wt% Na2SO4 as solids. C-401 total 1,512 of 1,700 lb/h.
6. All methanol vessels N2 blanketed, vents to E-111, VH-2 (N2 is TI-11). V-112 and TK-119: 2 in. WC max.
7. No carbon steel in contact with acidic methanol, treated oil line included. All streams atmospheric.
8. Dashed = existing plant. Solid = Area 110, from the idle list unless marked new (new tags proposed). TI = tie-in.
SOTO STREET BY-PRODUCTS COMPANY
PLANT 2, LOS ANGELES, CA
PROCESS FLOW DIAGRAM: HFFA GREASE ESTERIFICATION, AREA 110
DWG NO.  PFD-2-110
REV  A
SHEET 1 OF 1
DRAWN  K. Huang
CHECKED
SCALE  None
DATE  04/17/2026
```
