# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Build\_Instruction\_SM-60D.docx

[Open the file](output/Build_Instruction_SM-60D.docx) · Word document, 38 KB

**Build Instruction: SM-60 Rev D stack module**

For Luis Owens, Production. Order HSC-60418, 26 modules, start Monday 23 February 2026. ECO-25-118, PRA-26-004.

| **Do not kit until PRA-26-004 is signed and dated. Check with the Production Release Engineer.** |
|--------------------------------------------------------------------------------------------------|

**1 Kit one module from one column only. Never mix columns.**

|                                                   | **Kit N**        | **Kit S1**         | **Kit S2**      |
|---------------------------------------------------|------------------|--------------------|-----------------|
| Build                                             | 6 modules, first | 12 modules, second | 8 modules, last |
| Mark the module                                   | Suffix -N        | Standard           | Standard        |
| Plate BPP-2100 Rev D: no. on lifting tab. 62 each | **Cavity 1**     | **Cavity 1**       | **Cavity 2**    |
| Gasket GSK-2210 Rev C: lot on bag. 62 each        | **Lot 2547**     | **Lot 2551**       | **Lot 2547**    |
| MEA-2300 Rev C: lot on tray. 61 each              | **Lot 5518**     | **Lot 5518**       | **Lot 5524**    |

Stores: cavity 1 A-14-2, cavity 2 A-14-3; gasket 2547 B-03-1, gasket 2551 B-03-2; MEAs Dry 2. Quantities include spares (the stack takes 61 plates, 60 gaskets, 60 MEAs).

**2 The same in every kit, one of each**

| **Part**                  | **Use**                                                 | **Do not use (hold cage)**            |
|---------------------------|---------------------------------------------------------|---------------------------------------|
| Compression pack CMP-2410 | **Rev A**, lot 771-04, phosphate and oil finish. C-08-1 | Rev B, lot 88213, bright zinc springs |
| Shut-off valve SOV-3105   | **-1**, Halvorsen HX-12. C-11-5                         | -2, Tri-Lakes TF-220                  |
| Manifold MNF-2520         | Rev B, D-02-1. Up to 312.6 mm long is accepted          | –                                     |
| Collector pair CCP-2610   | Rev B, D-02-4                                           | –                                     |
| Gaskets                   | Only the lots in section 1                              | **Lot 2603**, in any kit              |

**3 Build**

**1.** Before pressing, a second person checks tab number, bag label and tray label against section 1. Write cavity, gasket lot and MEA lot on the traveler.

**2.** Press to working height. Clamp load must read 33 to 36 kN; if not, stop. Record it.

**3.** Spares go back to the same lot and location. Do not use them to fill another kind of kit.

**4.** **Do not start the last two kits S2** until all eight -N modules (six kits N, pilots 0101 and 0105) have passed every test. Their lot 2547 gaskets are the only replacement.

**5.** If a kit is short or a label does not match, stop and call the Production Release Engineer. Do not substitute.

**4 Leakage test TP-118, every module**

Charge to 100 kPa with dry nitrogen and settle at least 10 minutes. Wait until the gas temperature moves no more than 0.1 °C in 10 minutes. Isolate. Read pressure and gas temperature at the start and after 20 minutes.

| **Corrected decay = (start pressure − end pressure) + 0.68 × (end temperature − start temperature). Pass: 0.40 kPa max.** |
|---------------------------------------------------------------------------------------------------------------------------|

Example, pilot 0107: pressure fell 0.22 kPa while the gas warmed 1.04 °C. 0.22 + 0.68 × 1.04 = 0.93 kPa: **fail**. Record both temperatures. If a module fails, tag it and call Tamika Watkins, Quality. Modules that pass go on to TP-119, TP-120 and TP-121, limits unchanged.

**5 Pilot modules**

| **Serial SM60D-**  | **Action**                                                                                                                                                                                                           |
|--------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 0101, 0102         | Ready to ship. Mark **0101 as -N**; 0102 is standard.                                                                                                                                                                |
| 0104               | Repeat TP-118 as above. Standard.                                                                                                                                                                                    |
| 0105               | Remove valve -2, fit SOV-3105-1, repeat TP-118. Mark as **-N**.                                                                                                                                                      |
| 0103, 0106 to 0112 | **Do not ship.** Tag for teardown. 0109 to 0112 first: zinc springs may break under load, so keep them guarded and unload in the press. Keep plates from 0108, 0110 and 0112 (cavity 1) for cleaning and inspection. |

**Finish all builds and tests by 25 March. Shipment is 27 March.**

## PRA-26-004\_Calculations.xlsx

[Open the file](output/PRA-26-004_Calculations.xlsx) · Excel workbook, 64 KB

**Sheet: Summary**

| PRA-26-004 supporting calculations: SM-60 Rev D stack module |   |   |   |   |   |
|---|---|---|---|---|---|
| ECO-25-118. All results below are linked to the sheets named. Blue = typed input, black = formula. |   |   |   |   |   |
| What can ship by 27 March 2026 |   |   |   |   |   |
|   | Suffix -N | Standard | Total | Where |   |
| Ordered, HSC-60418 | 8 | 28 | 36 | Inputs |   |
| New builds | 6 | 20 | 26 | Allocation, A to C |   |
| Pilot modules | 2 | 2 | 4 | Pilot modules |   |
| Ship by 27 March | 8 | 22 | 30 | Covers all of Phase 1 and 6 of Phase 2 |   |
| To follow | 0 | 6 | 6 | Remaining 6 |   |
| Permitted kits |   |   |   |   |   |
| Kit | Plate cavity | Gasket lot | MEA lot | Build | Sold as |
| N | 1 | 2547 | 5518 | 6 | Suffix -N |
| S1 | 1 | 2551 | 5518 | 12 | Standard only |
| S2 | 2 | 2547 | 5524 | 8 | Standard only |
| Compression of the permitted kits |   |   |   |   |   |
| Kit | Seal low, % | Seal high, % | GDL low, % | GDL high, % | Limits (low and high are mean ± 3 std dev) |
| N | 25.315 | 29.6138 | 19.564 | 23.8821 | Seal 22 to 32, GDL 15 to 25 |
| S1 | 20.5446 | 25.2629 | 19.564 | 23.8821 | Seal 18 to 32, GDL 15 to 25 |
| S2 | 21.0165 | 25.4884 | 17.1506 | 21.2086 | Seal 18 to 32, GDL 15 to 25 |
| Checks |   |   |   |   |   |
| Check | Result | Where |   |   |   |
| No material short | OK | Allocation, B |   |   |   |
| No mix gives more modules with the -N line filled | OK | Allocation, C |   |   |   |
| All kits inside ICD limits | OK | ICD fit, C |   |   |   |
| All four pilots for sale are tight, corrected | OK | Leakage corrected |   |   |   |
| Sheets |   |   |   |   |   |
| Inputs | Limits, stock, kit quantities, order |   |   |   |   |
| Lot statistics | Mean, spread and capability by cavity and lot |   |   |   |   |
| ICD fit | Seal and GDL compression for every pairing; DVP&amp;R stacks on the same basis |   |   |   |   |
| Leakage corrected | TP-118 results corrected for gas temperature; basis for closing NCR-26-014 |   |   |   |   |
| Pilot modules | Each serial: configuration, results, disposition |   |   |   |   |
| Allocation | Build quantities, stock balance, proof of the maximum, order coverage |   |   |   |   |
| Remaining 6 | Material, dates and gasket height for the balance |   |   |   |   |
| Evidence by item | Class and evidence for the seven items; assumptions |   |   |   |   |
| Incoming data, Leakage log | Source readings |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Copied from the release package. Blue figures are typed from the source named; everything else in this workbook is calculated. |   |   |   |   |   |   |
| Limits |   |   |   |   |   |   |
| Characteristic | Minimum | Maximum | Unit | Source |   |   |
| Seal compression, standard | 18 | 32 | % | ICD-2001 section 3 |   |   |
| Seal compression, suffix -N | 22 | 32 | % | ICD-2001 section 3 |   |   |
| GDL compression, all | 15 | 25 | % | ICD-2001 section 3 |   |   |
| Groove depth G | 0.58 | 0.66 | mm | ECO section 2 |   |   |
| Recess depth R | 0.134 | 0.164 | mm | ECO section 2 |   |   |
| Bead height H | 0.74 | 0.86 | mm | ECO section 2 |   |   |
| MEA thickness T | 0.465 | 0.525 | mm | ECO section 2 |   |   |
| Frame thickness F | 0.095 | 0.105 | mm | ECO section 2 |   |   |
| TP-118 decay in 20 min |   | 0.4 | kPa | Pilot workbook, Tests and limits |   |   |
| Capability, each critical characteristic | 1.33 |   |   | QP-07-14 4.1 |   |   |
| GDL free thickness, one layer |   |   |   |   |   |   |
| MEA lot | t, mm | Source |   |   |   |   |
| 5518 | 0.23 | Northfield certificate. Not measured at incoming inspection |   |   |   |   |
| 5524 | 0.245 | Northfield certificate. Not measured at incoming inspection |   |   |   |   |
| Kit quantity per module and stock |   |   |   |   |   |   |
| Part | Identity | In stack | Kit with spares | On hand 13 Feb | Location | Note |
| BPP-2100 D | Cavity 1 | 61 | 62 | 1130 | A-14-2 | 8 weeks to replenish; press run 1,000 of each cavity minimum |
| BPP-2100 D | Cavity 2 | 61 | 62 | 1262 | A-14-3 | 8 weeks |
| GSK-2210 C | Lot 2547, E60P | 60 | 62 | 890 | B-03-1 | E60P ships 24 April if ordered by 6 March; 1,000 minimum |
| GSK-2210 C | Lot 2551, E60P | 60 | 62 | 765 | B-03-2 | as above |
| GSK-2210 C | Lot 2603, E60S | 60 | 62 | 2500 | B-03-4 | HOLD |
| MEA-2300 C | Lot 5518 | 60 | 61 | 1375 | Dry 2 | 11 weeks |
| MEA-2300 C | Lot 5524 | 60 | 61 | 690 | Dry 2 | 11 weeks |
| CMP-2410 A | Lot 771-04 | 1 | 1 | 27 | C-08-1 | 4 weeks. Approved, interchangeable (ECO section 1) |
| CMP-2410 B | Lot 88213 | 1 | 1 | 56 | C-08-2 | HOLD |
| SOV-3105-1 | Halvorsen HX-12 | 1 | 1 | 29 | C-11-5 | 3 weeks. Approved, interchangeable |
| SOV-3105-2 | Tri-Lakes TF-220 | 1 | 1 | 55 | C-11-6 | HOLD |
| MNF-2520 B | Batch 5521 | 1 | 1 | 44 | D-02-1 | 5 weeks |
| CCP-2610 B | 26-1140, pairs | 1 | 1 | 78 | D-02-4 | 4 weeks |
| Order and line |   |   |   |   |   |   |
| Line | Quantity | Source |   |   |   |   |
| Phase 1, suffix -N | 8 | HSC-60418 |   |   |   |   |
| Phase 1, standard | 16 | HSC-60418 |   |   |   |   |
| Phase 2, standard | 12 | HSC-60418; may follow up to 29 May if told by 20 Feb |   |   |   |   |
| Line capacity, 23 Feb to 25 Mar | 30 | ECO section 6, Luis Owens |   |   |   |   |
| Working days, 23 Feb to 25 Mar | 23 | Counted, Monday to Friday |   |   |   |   |

**Sheet: Lot statistics**

| Statistics and capability by cavity and by lot |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| QP-07-14 4.1 asks for capability on each process stream. The incoming summary pools the streams, which hides the difference between them. |   |   |   |   |   |   |   |   |   |   |   |
| Characteristic | Stream | Pieces | Mean | Std dev | Minimum | Maximum | Low limit | High limit | Capability | ≥ 1.33? | Supplier certificate |
| Groove depth G, mm | Cavity 1 | 50 | 0.6021 | 0.004 | 0.593 | 0.611 | 0.58 | 0.66 | 1.8258 | YES | 0.602 / 0.0040 / 1.83 |
| Groove depth G, mm | Cavity 2 | 50 | 0.637 | 0.0041 | 0.627 | 0.645 | 0.58 | 0.66 | 1.8668 | YES | 0.637 / 0.0041 / 1.87 |
| Recess depth R, mm | Cavity 1 | 50 | 0.14 | 0.0012 | 0.1377 | 0.1429 | 0.134 | 0.164 | 1.6699 | YES | 0.1400 / 0.0012 / 1.67 |
| Recess depth R, mm | Cavity 2 | 50 | 0.158 | 0.0012 | 0.1555 | 0.1609 | 0.134 | 0.164 | 1.6736 | YES | 0.1580 / 0.0012 / 1.67 |
| Bead height H, mm | Lot 2547 | 50 | 0.83 | 0.006 | 0.82 | 0.844 | 0.74 | 0.86 | 1.6567 | YES | 0.830 / 0.0060 / 1.66 |
| Bead height H, mm | Lot 2551 | 50 | 0.7809 | 0.006 | 0.768 | 0.794 | 0.74 | 0.86 | 2.2684 | YES | 0.781 / 0.0060 / 2.27 |
| Bead height H, mm | Lot 2603 | 50 | 0.8021 | 0.0061 | 0.79 | 0.815 | 0.74 | 0.86 | 3.1665 | YES | 0.802 / 0.0061 / 3.17 |
| MEA thickness T, mm | Lot 5518 | 50 | 0.4799 | 0.0021 | 0.476 | 0.484 | 0.465 | 0.525 | 2.424 | YES | 0.480 / - / 2.42 |
| MEA thickness T, mm | Lot 5524 | 50 | 0.51 | 0.0021 | 0.506 | 0.516 | 0.465 | 0.525 | 2.4243 | YES | 0.510 / - / 2.42 |
| Frame thickness F, mm | Lot 5518 | 50 | 0.1 | 0.001 | 0.0982 | 0.103 | 0.095 | 0.105 | 1.6744 | YES | 0.1000 / - / 1.67 |
| Frame thickness F, mm | Lot 5524 | 50 | 0.1 | 0.001 | 0.0979 | 0.1024 | 0.095 | 0.105 | 1.6626 | YES | 0.1000 / - / 1.66 |
| For comparison: the same data pooled |   |   |   |   |   |   |   |   |   |   |   |
| G, cavities pooled | Pooled | 100 | 0.6195 | 0.018 | 0.593 | 0.645 | 0.58 | 0.66 | 0.7311 |   |   |
| R, cavities pooled | Pooled | 100 | 0.149 | 0.0091 | 0.1377 | 0.1609 | 0.134 | 0.164 | 0.5481 |   |   |
| H, lots pooled | Pooled | 150 | 0.8043 | 0.0211 | 0.768 | 0.844 | 0.74 | 0.86 | 0.8814 |   |   |
| T, lots pooled | Pooled | 100 | 0.495 | 0.0152 | 0.476 | 0.516 | 0.465 | 0.525 | 0.6555 |   |   |
| Reading: every stream passes on its own. Each pooled set is two or three separate populations, so its mean describes no part we hold. No plate is near the pooled R mean of 0.149 mm. |   |   |   |   |   |   |   |   |   |   |   |
| Other critical characteristics (no piece data in the package) |   |   |   |   |   |   |   |   |   |   |   |
| Characteristic | Stream | Pieces | Mean | Std dev | Minimum | Maximum | Low limit | High limit | Capability | ≥ 1.33? | Note |
| Manifold flatness, mm | Batch 5521 | 12 | 0.07 | 0.0123 | 0.05 | 0.09 |   | 0.15 | 2.172 | YES | Std dev estimated from the range, d2 = 3.258 for 12 pieces |
| Manifold length, mm | Batch 5521 | 12 | 312.6 |   | 312.5 | 312.6 | 311.5 | 312.5 | Not capable | NO | 9 of 12 over 312.5. Accepted use as is under QP-07-14 4.5 |
| Pack Rev B load, kN | Lot 88213 | 6 | 34.6 | 0.5919 | 33.8 | 35.3 | 33 | 36 | 0.7884 | NO | Estimated from the range, d2 = 2.534 for 6 packs. The supplier’s 10 packs give about 1.1. Show capability before Rev B is released; it is held for embrittlement in any case |

**Sheet: ICD fit**

| Seal and GDL compression by pairing (ICD-2001) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Seal = (H − G)/H.  GDL = (T − F − 2R)/(2t).  Std dev by root sum of squares of the part std devs. Limits apply at every cell, so both the ±3 std dev range and the measured extremes must be inside. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Seal compression, % |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Plate cavity | Gasket lot | Mean G | Mean H | Mean, % | Std dev | Mean − 3 sd | Mean + 3 sd | Measured worst low | Measured worst high | Cells of 60 below 18 % | Cells of 60 below 22 % | Standard 18 to 32? | -N 22 to 32? | Pilot modules so built |
| 1 | 2547 | 0.6021 | 0.83 | 27.4644 | 0.7165 | 25.315 | 29.6138 | 25.4878 | 29.7393 | 0 | 0 | YES | YES | 0101 0105 0108 |
| 1 | 2551 | 0.6021 | 0.7809 | 22.9038 | 0.7864 | 20.5446 | 25.2629 | 20.4427 | 25.3149 | 0 | 7.5135 | YES | NO | 0102 0112 |
| 1 | 2603 | 0.6021 | 0.8021 | 24.9358 | 0.7603 | 22.655 | 27.2166 | 22.6582 | 27.2393 | 0 | 0.0034 | YES | YES | 0110 |
| 2 | 2547 | 0.637 | 0.83 | 23.2525 | 0.7453 | 21.0165 | 25.4884 | 21.3415 | 25.7109 | 0 | 2.7861 | YES | NO | 0104 0109 |
| 2 | 2551 | 0.637 | 0.7809 | 18.427 | 0.8189 | 15.9703 | 20.8837 | 16.0156 | 21.0327 | 18.0624 | 59.9996 | NO | NO | 0103 0106 0107 |
| 2 | 2603 | 0.637 | 0.8021 | 20.577 | 0.7915 | 18.2025 | 22.9516 | 18.3544 | 23.0675 | 0.0339 | 57.8338 | YES | NO | 0111 |
| B. GDL compression, % |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Plate cavity | MEA lot | Mean R | Mean T | Mean, % | Std dev | Mean − 3 sd | Mean + 3 sd | Measured worst low | Measured worst high | Cells of 60 below 15 % | Cells of 60 above 25 % | 15 to 25? | t, mm | Pilot modules so built |
| 1 | 5518 | 0.14 | 0.4799 | 21.723 | 0.7197 | 19.564 | 23.8821 | 18.9565 | 24 | 0 | 0.0002 | YES | 0.23 | 0101 0102 0105 0110 0112 |
| 1 | 5524 | 0.14 | 0.51 | 26.5241 | 0.6774 | 24.4917 | 28.5564 | 24.0408 | 29.1224 | 0 | 59.266 | NO | 0.245 | 0108 |
| 2 | 5518 | 0.158 | 0.4799 | 13.8996 | 0.7185 | 11.7441 | 16.055 | 11.1304 | 16.2609 | 56.2313 | 0 | NO | 0.23 | 0107 0109 |
| 2 | 5524 | 0.158 | 0.51 | 19.1796 | 0.6763 | 17.1506 | 21.2086 | 16.6939 | 21.8571 | 0 | 0 | YES | 0.245 | 0103 0104 0106 0111 |
| C. All twelve combinations |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Plate cavity | Gasket lot | MEA lot | Seal, standard | Seal, -N | GDL | Compound released? | Build as standard? | Build as -N? | Kit name |   |   |   |   |   |
| 1 | 2547 | 5518 | YES | YES | YES | YES | YES | YES | N |   |   |   |   |   |
| 1 | 2547 | 5524 | YES | YES | NO | YES | NO | NO |   |   |   |   |   |   |
| 1 | 2551 | 5518 | YES | NO | YES | YES | YES | NO | S1 |   |   |   |   |   |
| 1 | 2551 | 5524 | YES | NO | NO | YES | NO | NO |   |   |   |   |   |   |
| 1 | 2603 | 5518 | YES | YES | YES | NO | NO | NO |   |   |   |   |   |   |
| 1 | 2603 | 5524 | YES | YES | NO | NO | NO | NO |   |   |   |   |   |   |
| 2 | 2547 | 5518 | YES | NO | NO | YES | NO | NO |   |   |   |   |   |   |
| 2 | 2547 | 5524 | YES | NO | YES | YES | YES | NO | S2 |   |   |   |   |   |
| 2 | 2551 | 5518 | NO | NO | NO | YES | NO | NO |   |   |   |   |   |   |
| 2 | 2551 | 5524 | NO | NO | YES | YES | NO | NO |   |   |   |   |   |   |
| 2 | 2603 | 5518 | YES | NO | NO | NO | NO | NO |   |   |   |   |   |   |
| 2 | 2603 | 5524 | YES | NO | YES | NO | NO | NO |   |   |   |   |   |   |
| Note. By average alone, cavity 1 with lot 2551 (22.9 %) and cavity 2 with lot 2547 (23.3 %) would also clear the -N minimum of 22 %. They do not clear it at every cell: the model expects about 8 and 3 cells of 60 below 22 %. Lot 2603 fits dimensionally in both cavities as standard, but it is on … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| D. DVP&amp;R stacks on the same basis (means as reported) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Article | Cavity | G | H | R | T | t | Seal, % | GDL, % | Nearest kit |   |   |   |   |   |
| DV-07 | 1 | 0.604 | 0.829 | 0.1404 | 0.481 | 0.23 | 27.1411 | 21.7826 | N |   |   |   |   |   |
| DV-08 | 1 | 0.603 | 0.829 | 0.1401 | 0.481 | 0.23 | 27.2618 | 21.913 | N (T3a, −40 °C) |   |   |   |   |   |
| DV-09 | 2 | 0.636 | 0.829 | 0.1578 | 0.509 | 0.245 | 23.2811 | 19.0612 | S2 (T3b, −25 °C) |   |   |   |   |   |
| F taken as 0.100 mm. Kits N and S2 match tested stacks. Kit S1 (lot 2551 on cavity 1) was not run in DVP&amp;R; it is covered by QP-07-14 4.3: same plate material, same E60P compound and process, same MEA materials, every ICD characteristic inside its limits. Pilots 0102 and 0112 show the same fit … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Leakage corrected**

| TP-118 leakage corrected to constant gas temperature |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Corrected decay = p0 − p20 × T0/T20, with p absolute (gauge + barometer) and T in kelvin. TP-118 as written subtracts gauge pressures and ignores temperature. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Serial | Test start | p start, kPa g | p end, kPa g | T start, °C | T end, °C | T change, °C | Barometer, kPa | Decay as recorded, kPa | As recorded | Corrected decay, kPa | Corrected result | Cavity | Gasket lot | Short rule: + 0.68 per °C |
| SM60D-0101 | 2026-01-26 14:10 | 100.42 | 100.3 | 20.8 | 20.85 | 0.05 | 99.21 | 0.12 | PASS | 0.1539 | PASS | 1 | 2547 | 0.154 |
| SM60D-0102 | 2026-01-26 15:05 | 100.18 | 99.94 | 20.9 | 20.82 | -0.08 | 99.18 | 0.24 | PASS | 0.1858 | PASS | 1 | 2551 | 0.1856 |
| SM60D-0103 | 2026-01-27 10:25 | 100.35 | 100.14 | 18.1 | 19.02 | 0.92 | 98.64 | 0.21 | PASS | 0.8359 | FAIL | 2 | 2551 | 0.8356 |
| SM60D-0104 | 2026-01-28 06:35 | 100.27 | 99.68 | 19.4 | 18.78 | -0.62 | 99.87 | 0.59 | FAIL | 0.1662 | PASS | 2 | 2547 | 0.1684 |
| SM60D-0105 | 2026-01-28 07:20 | 100.51 | 99.88 | 19.9 | 19.19 | -0.71 | 99.9 | 0.63 | FAIL | 0.1448 | PASS | 1 | 2547 | 0.1472 |
| SM60D-0106 | 2026-01-28 10:40 | 100.22 | 100.05 | 17.6 | 18.38 | 0.78 | 99.95 | 0.17 | PASS | 0.7051 | FAIL | 2 | 2551 | 0.7004 |
| SM60D-0107 | 2026-01-28 11:30 | 100.39 | 100.17 | 18.3 | 19.34 | 1.04 | 99.96 | 0.22 | PASS | 0.9316 | FAIL | 2 | 2551 | 0.9272 |
| SM60D-0108 | 2026-01-28 14:45 | 100.3 | 100.22 | 20.6 | 20.72 | 0.12 | 99.98 | 0.08 | PASS | 0.1618 | PASS | 1 | 2547 | 0.1616 |
| SM60D-0109 | 2026-01-29 15:20 | 100.44 | 100.16 | 21 | 20.85 | -0.15 | 99.02 | 0.28 | PASS | 0.1784 | PASS | 2 | 2547 | 0.178 |
| SM60D-0110 | 2026-01-29 12:55 | 100.26 | 100.39 | 19.7 | 20.11 | 0.41 | 99.05 | -0.13 | PASS | 0.1488 | PASS | 1 | 2603 | 0.1488 |
| SM60D-0111 | 2026-01-30 13:40 | 100.33 | 100.3 | 20.2 | 20.4 | 0.2 | 99.43 | 0.03 | PASS | 0.1661 | PASS | 2 | 2603 | 0.166 |
| SM60D-0112 | 2026-01-30 15:10 | 100.47 | 100.12 | 20.9 | 20.68 | -0.22 | 99.41 | 0.35 | PASS | 0.2006 | PASS | 1 | 2551 | 0.2004 |
| Failures by gasket lot |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gasket lot | Modules | Over limit, as recorded | Over limit, corrected |   |   |   |   |   |   |   |   |   |   |   |
| 2547 | 5 | 2 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| 2551 | 5 | 0 | 3 |   |   |   |   |   |   |   |   |   |   |   |
| 2603 | 2 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| 2551, cavity 1 | 2 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| 2551, cavity 2 | 3 | 0 | 3 |   |   |   |   |   |   |   |   |   |   |   |
| Reading. At about 200 kPa absolute and 293 K, 1 °C is worth 0.68 kPa, more than the whole 0.40 kPa limit. Modules 0104 and 0105 were tested early on 28 January with the gas cooling 0.6 to 0.7 °C; the cooling, not a leak, took them over the limit. Modules 0103, 0106 and 0107 were warming 0.8 to 1.0 … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Short rule for the shop floor: corrected decay = recorded decay + 0.68 × (end temperature − start temperature). Column O shows it agrees with column K within 0.01 kPa and gives the same pass or fail for all twelve. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Pilot modules**

| Pilot modules: as built, measured, and disposition |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| As-built data from the travelers; end-of-line data from the pilot workbook; fit from ICD fit; leakage corrected. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Serial | Cavity | Gasket lot | MEA lot | Pack | Valve | Seal mean, % | GDL mean, % | Corrected decay, kPa | HFR, mΩ·cm² | Stack V | Lowest cell V | Fit, standard? | Fit, -N? | Leak result | Disposition |
| SM60D-0101 | 1 | 2547 | 5518 | Rev A | SOV-3105-1 | 27.4644 | 21.723 | 0.1539 | 60.7 | 40 | 0.649 | YES | YES | PASS | Ship as -N |
| SM60D-0102 | 1 | 2551 | 5518 | Rev A | SOV-3105-1 | 22.9038 | 21.723 | 0.1858 | 61.1 | 40 | 0.648 | YES | NO | PASS | Ship as standard |
| SM60D-0103 | 2 | 2551 | 5524 | Rev A | SOV-3105-1 | 18.427 | 19.1796 | 0.8359 | 64 | 39.8 | 0.646 | NO | NO | FAIL | Not for sale. Tear down |
| SM60D-0104 | 2 | 2547 | 5524 | Rev A | SOV-3105-1 | 23.2525 | 19.1796 | 0.1662 | 63.7 | 39.7 | 0.643 | YES | NO | PASS | Ship as standard after retest |
| SM60D-0105 | 1 | 2547 | 5518 | Rev A | SOV-3105-2 | 27.4644 | 21.723 | 0.1448 | 60.8 | 40 | 0.65 | YES | YES | PASS | Ship as -N after valve exchange and retest |
| SM60D-0106 | 2 | 2551 | 5524 | Rev A | SOV-3105-1 | 18.427 | 19.1796 | 0.7051 | 62.9 | 39.7 | 0.645 | NO | NO | FAIL | Not for sale. Tear down |
| SM60D-0107 | 2 | 2551 | 5518 | Rev A | SOV-3105-1 | 18.427 | 13.8996 | 0.9316 | 71.6 | 39.1 | 0.626 | NO | NO | FAIL | Not for sale. Tear down |
| SM60D-0108 | 1 | 2547 | 5524 | Rev A | SOV-3105-1 | 27.4644 | 26.5241 | 0.1618 | 59.7 | 38.8 | 0.609 | NO | NO | PASS | Not for sale. Tear down |
| SM60D-0109 | 2 | 2547 | 5518 | Rev B | SOV-3105-2 | 23.2525 | 13.8996 | 0.1784 | 71.6 | 39.2 | 0.627 | NO | NO | PASS | Not for sale. Tear down |
| SM60D-0110 | 1 | 2603 | 5518 | Rev B | SOV-3105-2 | 24.9358 | 21.723 | 0.1488 | 60.7 | 40 | 0.648 | YES | YES | PASS | Not for sale. Tear down |
| SM60D-0111 | 2 | 2603 | 5524 | Rev B | SOV-3105-2 | 20.577 | 19.1796 | 0.1661 | 62.9 | 39.9 | 0.644 | YES | NO | PASS | Not for sale. Tear down |
| SM60D-0112 | 1 | 2551 | 5518 | Rev B | SOV-3105-2 | 22.9038 | 21.723 | 0.2006 | 62.2 | 40.1 | 0.648 | YES | NO | PASS | Not for sale. Tear down |
| Ship as -N |   |   |   |   |   |   |   |   |   |   |   |   |   |   | 2 |
| Ship as standard |   |   |   |   |   |   |   |   |   |   |   |   |   |   | 2 |
| End-of-line limits: stack 38.4 V minimum, lowest cell 0.600 V minimum, HFR 75 mΩ·cm² maximum, crossover 2.5 mA/cm² maximum, insulation 1 MΩ minimum. All twelve modules pass all of these, so the end-of-line test does not detect a wrong pairing; it has to be prevented at kitting. Fit is judged on the … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Allocation**

| How many modules from the material in stores |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| One plate cavity, one gasket lot and one MEA lot per module (ICD-2001 section 4). Kit quantities include spares (ECO section 3). |   |   |   |   |   |   |   |   |
| A. Chosen allocation |   |   |   |   |   |   |   |   |
|   | Kit N | Kit S1 | Kit S2 | Total new | Pilots | To ship |   |   |
| Plate cavity | 1 | 1 | 2 |   |   |   |   |   |
| Gasket lot | 2547 | 2551 | 2547 |   |   |   |   |   |
| MEA lot | 5518 | 5518 | 5524 |   |   |   |   |   |
| Modules to build | 6 | 12 | 8 | 26 | 4 | 30 |   |   |
| as suffix -N | 6 | 0 | 0 | 6 | 2 | 8 |   |   |
| as standard | 0 | 12 | 8 | 20 | 2 | 22 |   |   |
| B. Stock check |   |   |   |   |   |   |   |   |
| Material | Per kit | Used by new builds | Used by pilots | On hand | Left over | Enough? | Kits the stock allows |   |
| Plates, cavity 1 | 62 | 1116 | 0 | 1130 | 14 | OK | 18 |   |
| Plates, cavity 2 | 62 | 496 | 0 | 1262 | 766 | OK | 20 |   |
| Gaskets, lot 2547 | 62 | 868 | 0 | 890 | 22 | OK | 14 |   |
| Gaskets, lot 2551 | 62 | 744 | 0 | 765 | 21 | OK | 12 |   |
| MEA, lot 5518 | 61 | 1098 | 0 | 1375 | 277 | OK | 22 |   |
| MEA, lot 5524 | 61 | 488 | 0 | 690 | 202 | OK | 11 |   |
| Pack CMP-2410 Rev A | 1 | 26 | 0 | 27 | 1 | OK | 27 |   |
| Valve SOV-3105-1 | 1 | 26 | 1 | 29 | 2 | OK | 28 |   |
| Manifold MNF-2520 Rev B | 1 | 26 | 0 | 44 | 18 | OK | 44 |   |
| Collectors CCP-2610 Rev B | 1 | 26 | 0 | 78 | 52 | OK | 78 |   |
| Line capacity to 25 March | 1 | 26 | 0 | 30 | 4 | OK | 30 |   |
| One valve SOV-3105-1 goes to pilot 0105 in exchange for its -2. The line also has two pilot retests and one valve exchange to do; that is under an hour each and is not counted as a build. |   |   |   |   |   |   |   |   |
| C. Why 26 new builds is the most, and why 6 of them must be kit N |   |   |   |   |   |   |   |   |
| Kit N built | Kit S1, most possible | Kit S2, most possible | New builds | -N to ship, with 2 pilots | Standard to ship, with 2 pilots | Total that fits the order | -N short of 8 | Short of 36 |
| 0 | 12 | 11 | 23 | 2 | 25 | 27 | 6 | 9 |
| 1 | 12 | 11 | 24 | 3 | 25 | 28 | 5 | 8 |
| 2 | 12 | 11 | 25 | 4 | 25 | 29 | 4 | 7 |
| 3 | 12 | 11 | 26 | 5 | 25 | 30 | 3 | 6 |
| 4 | 12 | 10 | 26 | 6 | 24 | 30 | 2 | 6 |
| 5 | 12 | 9 | 26 | 7 | 23 | 30 | 1 | 6 |
| 6 | 12 | 8 | 26 | 8 | 22 | 30 | 0 | 6 |
| 7 | 11 | 7 | 25 | 9 | 20 | 28 | 0 | 8 |
| 8 | 10 | 6 | 24 | 10 | 18 | 26 | 0 | 10 |
| 9 | 9 | 5 | 23 | 11 | 16 | 24 | 0 | 12 |
| 10 | 8 | 4 | 22 | 12 | 14 | 22 | 0 | 14 |
| 11 | 7 | 3 | 21 | 13 | 12 | 20 | 0 | 16 |
| 12 | 6 | 2 | 20 | 14 | 10 | 18 | 0 | 18 |
| 13 | 5 | 1 | 19 | 15 | 8 | 16 | 0 | 20 |
| 14 | 4 | 0 | 18 | 16 | 6 | 14 | 0 | 22 |
| Every kit needs 62 gaskets from lot 2547 or 2551. Stock allows 14 + 12 = 26 kits, whatever the mix. Any more than 6 kit N takes cavity 1 plates from kit S1; any fewer leaves the -N line short. The green row is the only one that gives 8 -N modules and the full 30. |   |   |   |   |   |   |   |   |
| D. Against the order |   |   |   |   |   |   |   |   |
| Line | Ordered | Ship by 27 March | To follow |   |   |   |   |   |
| Phase 1, suffix -N | 8 | 8 | 0 |   |   |   |   |   |
| Phase 1, standard | 16 | 16 | 0 |   |   |   |   |   |
| Phase 2, standard | 12 | 6 | 6 |   |   |   |   |   |
| Total | 36 | 30 | 6 |   |   |   |   |   |
| E. Other cases considered |   |   |   |   |   |   |   |   |
| Case | Kit N | Kit S1 | Kit S2 | New builds | Pilots | Total | -N | Remark |
| No spares in the kits (61 plates, 60 gaskets, 60 MEA) | 6 | 12 | 8 | 26 | 4 | 30 | 8 | No gain: the gasket lots still give 14 and 12 |
| NCR recommendation followed, E60S held | 0 | 12 | 0 | 12 | 1 | 13 | 0 | Lot 2547 quarantined: no -N module at all; only 0102 left of the pilots |
| One kit N stack lost at end of line | 6 | 12 | 7 | 25 | 4 | 29 | 8 | A seventh kit N is built from the last kit S2 gaskets. The lost stack’s plates are cleaned and reused. One standard module fewer, taken from Phase 2 |
| F. Receipts against stock |   |   |   |   |   |   |   |   |
| Material | Received | In pilots (stack qty) | On hand | Other issues |   |   |   |   |
| Gaskets, lot 2547 | 1210 | 300 | 890 | 20 |   |   |   |   |
| Gaskets, lot 2551 | 1085 | 300 | 765 | 20 |   |   |   |   |
| Gaskets, lot 2603 | 2634 | 120 | 2500 | 14 |   |   |   |   |
| MEA, lot 5518 | 1820 | 420 | 1375 | 25 |   |   |   |   |
| MEA, lot 5524 | 1010 | 300 | 690 | 20 |   |   |   |   |

… (5 more rows in the original file)

**Sheet: Remaining 6**

| The 6 modules that follow |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| What they can be built from, what must be ordered, and the gasket bead height to ask for. |   |   |   |   |   |   |   |   |
| A. Material for 6 standard modules: 3 on cavity 1 with MEA 5518, 3 on cavity 2 with MEA 5524 |   |   |   |   |   |   |   |   |
| Material | Needed | Left in stores | Recovered from pilots | To order, minimum | Note |   |   |   |
| Plates, cavity 1 | 186 | 14 | 183 | 0 | Recovered: 61 plates each from 0108, 0110 and 0112, after cleaning and inspection (ECO section 4) |   |   |   |
| Plates, cavity 2 | 186 | 766 | 0 | 0 | Ample |   |   |   |
| Gaskets, E60P | 372 | 0 | 0 | 372 | 22 and 21 pieces left of lots 2547 and 2551: too few for a kit, and lots may not be mixed. Supplier minimum 1,000 |   |   |   |
| MEA, lot 5518 | 183 | 277 | 0 | 0 | In stores |   |   |   |
| MEA, lot 5524 | 183 | 202 | 0 | 0 | In stores |   |   |   |
| Pack CMP-2410 Rev A | 6 | 1 | 0 | 5 | Order 7 to carry two spare |   |   |   |
| Valve SOV-3105-1 | 6 | 2 | 0 | 4 | Order 6 to carry two spare |   |   |   |
| Manifold MNF-2520 Rev B | 6 | 18 | 0 | 0 | In stores |   |   |   |
| Collectors CCP-2610 Rev B | 6 | 52 | 0 | 0 | In stores |   |   |   |
| Cavity 1 plates that may be rejected | 11 |   |   |   | If more than this fail reinspection, new plates are needed |   |   |   |
| B. Dates |   |   |   |   |   |   |   |   |
| Step | Lead, weeks | If ordered | Arrives | Latest order for 11 May | Note |   |   |   |
| Gaskets, E60P |   | 2026-02-23 | 2026-04-24 | 2026-03-06 | Supplier ships 24 April if the order is in hand by 6 March |   |   |   |
| Packs Rev A | 4 | 2026-02-23 | 2026-03-23 | 2026-04-13 |   |   |   |   |
| Valves SOV-3105-1 | 3 | 2026-02-23 | 2026-03-16 | 2026-04-20 |   |   |   |   |
| Plates, fallback only | 8 | 2026-03-13 | 2026-05-08 | 2026-03-16 | Needed only if recovered plates fail. 1,000 of each cavity minimum |   |   |   |
| MEA, fallback only | 11 | 2026-02-23 | 2026-05-11 | 2026-02-23 | Would let more kits be built on cavity 2 plates. Not needed in the plan |   |   |   |
| Receive and inspect gasket lot |   | 2026-04-27 | 2026-05-01 |   | Full incoming inspection, then PRA amendment naming the lot |   |   |   |
| Build 6 and end-of-line |   | 2026-05-04 | 2026-05-14 |   | At the line rate of 30 in 23 working days, plus 3 days for test |   |   |   |
| Plan to ship |   | 2026-05-15 |   |   | Customer limit 29 May: two weeks in hand |   |   |   |
| C. Bead height to specify on the gasket order (supplier holds ± 0.02 mm) |   |   |   |   |   |   |   |   |
| Target H, mm | Cavity 1 lowest, % | Cavity 1 highest, % | Cavity 2 lowest, % | Cavity 2 highest, % | Standard, both cavities? | Capability at sd 0.006 | Usable? | Note |
| 0.8 | 21.2638 | 28.0515 | 16.7526 | 23.8158 | NO | 3.3333 | NO |   |
| 0.81 | 22.2604 | 28.9184 | 17.8064 | 24.7337 | NO | 2.7778 | NO |   |
| 0.82 | 23.2322 | 29.7646 | 18.8338 | 25.6297 | YES | 2.2222 | YES |   |
| 0.83 | 24.1799 | 30.5909 | 19.8358 | 26.5047 | YES | 1.6667 | YES | Choose this: same height as the DVP&amp;R gaskets and lot 2547 |
| 0.84 | 25.1046 | 31.398 | 20.8135 | 27.3593 | YES | 1.1111 | NO |   |
| 0.85 | 26.0069 | 32.1865 | 21.7675 | 28.1942 | NO | 0.5556 | NO |   |
| Corner values: bead at target ± 0.02 mm against groove at mean ± 3 std dev. At 0.830 mm cavity 1 also clears the -N minimum of 22 %. Cavity 2 does not clear it at any height that keeps 1.33 capability inside the drawing limit of 0.86 mm, so -N stays on cavity 1. |   |   |   |   |   |   |   |   |
| D. What would end the cavity pairing: both cavities corrected to G 0.620 mm and R 0.1490 mm |   |   |   |   |   |   |   |   |
| Pairing | Mean, % | Lowest (−3 sd) | Highest (+3 sd) | Low limit | High limit | Inside? |   |   |
| Seal, lot height 0.830, for -N | 25.3012 | 23.1057 | 27.4968 | 22 | 32 | YES |   |   |
| Seal, lot height 0.781, standard | 20.6146 | 18.2005 | 23.0287 | 18 | 32 | YES |   |   |
| GDL, MEA lot 5518 | 17.8126 | 15.6535 | 19.9717 | 15 | 25 | YES |   |   |
| GDL, MEA lot 5524 | 22.8531 | 20.8207 | 24.8854 | 15 | 25 | YES |   |   |
| With a centred tool any plate could be used with either MEA lot and with E60P gaskets. Lot 5524 would have only about 0.1 point in hand, so the drawing limits for T and t need tightening at the same time. |   |   |   |   |   |   |   |   |
| E. Drawing tolerances alone do not protect the ICD limits |   |   |   |   |   |   |   |   |
| Characteristic, parts at drawing limits | Lowest, % | Highest, % | ICD low | ICD high | Inside? |   |   |   |
| Seal compression | 10.8108 | 32.5581 | 18 | 32 | NO |   |   |   |
| GDL compression, effect of R alone (T 0.495, t 0.235) | 14.2553 | 27.0213 | 15 | 25 | NO |   |   |   |

**Sheet: Evidence by item**

| Evidence and class by item |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| QP-07-14 section 4 applied to each item in ECO-25-118. |   |   |   |   |   |   |
| Item | Drawing and certificates | Capability by stream | DVP&amp;R tests required | DVP&amp;R evidence held | Finding | Class |
| 1 BPP-2100 D | Conforms. MRC-26-0047 | 1.67 to 1.87 | T1 to T7 | Complete: DV-07, 08, 09 | Sound. Cavities differ by 0.018 mm in R and 0.035 mm in G, so each fits only certain lots | LIMITED |
| 2 GSK-2210 C, E60P | Conforms. Lots 2547, 2551 | 1.66 to 2.3 | T1 to T5, T7 | Complete with lot 2538, same compound and cure, H 0.829 mm | Sound. Heights differ by 0.049 mm, so each lot fits only certain cavities | LIMITED |
| 2 GSK-2210 C, E60S | Conforms. Lot 2603. No post-cure stated | 3.1 | T1 to T5, T7 | None. “Similarity” claimed on hardness and D2000 callout | Different cure: sulfur 1.5, TMTD 1.0, MBT 0.5, zinc oxide 5 phr, against peroxide cure with none of these. Not the same material (4.3). Hydrogen seal, so LIMITED is barred (4.4) | HOLD |
| 3 MEA-2300 C | Conforms. Lots 5518, 5524 | 1.66 to 2.4 | T1 to T5 | Complete with lots 5490 and 5497 at the same T and t | Sound. GDL rolls differ by 0.015 mm per layer, so each lot fits one cavity | LIMITED |
| 4 CMP-2410 B | Load and hardness conform. Certificate 88213 shows no bake | Load only, see Lot statistics | T2, T3, T4, T8 | T8 only, 24 h, on packs not from lot 88213. T2 to T4 “similarity” | 46 to 48 HRC springs acid pickled and electroplated with zinc, then dried 10 min at 60 °C. No embrittlement relief bake. Delayed fracture can come after any test of a day’s length | HOLD |
| 5 SOV-3105-2 | Data sheet 220-DS. Class I Div 2 Groups C, D only | Seat leakage 0.4 to 1.1 mL/h, limit 5 | T3, T4, T9 | T9 only. T3 and T4 “data sheet” | Hydrogen is Group B. Not approved for our hydrogen compartment. Not the valve in the FC 1 listing report. Isolates hydrogen (4.4) | HOLD |
| 6 MNF-2520 B | Length 312.5 to 312.6, limit 312.5. All else conforms | Flatness about 2.2, from range | T2 to T7 | Complete: DV-07, 08, 09, all with Rev B | Length is between plain ends; 5.4 mm clear of the 318 mm cabinet stop; holes, faces and O-ring grooves in limits. Accept use as is (4.5) | FULL |
| 7 CCP-2610 B | Conforms. 26-1140 | No critical characteristic | T1, T2, T6 | Complete: DV-07, 08, 09 | Gold 1.2 to 1.4 µm, contact resistance 2.2 mΩ·cm² | FULL |
| Assumptions and points to check |   |   |   |   |   |   |
| 1. Limits “at every cell” are read as: mean ± 3 std dev, and the measured extremes, both inside the ICD limits. |   |   |   |   |   |   |
| 2. GDL free thickness t comes from the supplier certificate and is treated as one value per lot. A 0.005 mm error in t moves GDL compression by about 0.5 point (T fixed). |   |   |   |   |   |   |
| 3. DVP&amp;R T3a and T3b report decays of 0.16 and 0.19 kPa without gas temperatures. T5 was run in a chamber with a 4 h soak, so it is not in doubt. The T3 temperatures should be checked in the raw data. |   |   |   |   |   |   |
| 4. The springs’ plating standard (ASTM B633), and the bake schedule in ASTM B850, are cited from general knowledge; the standards are not in the package. Check the current editions before writing them into a purchase order. |   |   |   |   |   |   |
| 5. The plan assumes no stack is lost. Section E of Allocation shows what one lost -N stack costs. |   |   |   |   |   |   |
| 6. Stock is the count of 13 February, with nothing reserved elsewhere. |   |   |   |   |   |   |
| 7. The package holds no certificate for pack Rev A lot 771-04 or for the HX-12 valves on hand. Both are accepted as earlier released parts that remain on the approved list (QP-07-14 section 5; stores report). |   |   |   |   |   |   |
| 8. Cavity 1 plates recovered from pilot 0110 touched E60S gaskets only for the build and end-of-line test. Wash and inspect them with the rest; without them only 136 plates are left, enough for 2 kits, and new plates must be ordered. |   |   |   |   |   |   |

**Sheet: Incoming data**

| Incoming inspection data |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Piece readings from Incoming\_Inspection\_SM-60D.xlsx. Plates are sorted by cavity; nothing else is changed. |   |   |   |   |   |   |   |   |   |   |
| Piece | Cavity | G, mm | R, mm | Piece | Lot | H, mm | Piece | Lot | T, mm | F, mm |
| 2 | 1 | 0.606 | 0.1413 | 1 | 2547 | 0.836 | 1 | 5518 | 0.481 | 0.1004 |
| 3 | 1 | 0.603 | 0.1397 | 2 | 2547 | 0.826 | 2 | 5518 | 0.479 | 0.0997 |
| 6 | 1 | 0.604 | 0.1415 | 3 | 2547 | 0.831 | 3 | 5518 | 0.482 | 0.0998 |
| 7 | 1 | 0.601 | 0.1404 | 4 | 2547 | 0.835 | 4 | 5518 | 0.48 | 0.1 |
| 8 | 1 | 0.597 | 0.1394 | 5 | 2547 | 0.82 | 5 | 5518 | 0.479 | 0.0986 |
| 10 | 1 | 0.603 | 0.1398 | 6 | 2547 | 0.829 | 6 | 5518 | 0.479 | 0.101 |
| 11 | 1 | 0.603 | 0.1405 | 7 | 2547 | 0.835 | 7 | 5518 | 0.483 | 0.0982 |
| 13 | 1 | 0.605 | 0.1403 | 8 | 2547 | 0.829 | 8 | 5518 | 0.477 | 0.1006 |
| 14 | 1 | 0.601 | 0.1377 | 9 | 2547 | 0.826 | 9 | 5518 | 0.478 | 0.1002 |
| 15 | 1 | 0.601 | 0.1394 | 10 | 2547 | 0.829 | 10 | 5518 | 0.48 | 0.1008 |
| 18 | 1 | 0.597 | 0.1407 | 11 | 2547 | 0.824 | 11 | 5518 | 0.483 | 0.0987 |
| 19 | 1 | 0.606 | 0.1402 | 12 | 2547 | 0.838 | 12 | 5518 | 0.478 | 0.1001 |
| 21 | 1 | 0.604 | 0.1383 | 13 | 2547 | 0.82 | 13 | 5518 | 0.48 | 0.1003 |
| 25 | 1 | 0.607 | 0.1391 | 14 | 2547 | 0.838 | 14 | 5518 | 0.479 | 0.103 |
| 26 | 1 | 0.601 | 0.1406 | 15 | 2547 | 0.829 | 15 | 5518 | 0.479 | 0.0994 |
| 28 | 1 | 0.603 | 0.1414 | 16 | 2547 | 0.837 | 16 | 5518 | 0.482 | 0.1003 |
| 30 | 1 | 0.604 | 0.1399 | 17 | 2547 | 0.827 | 17 | 5518 | 0.48 | 0.1 |
| 34 | 1 | 0.6 | 0.1391 | 18 | 2547 | 0.838 | 18 | 5518 | 0.482 | 0.0991 |
| 35 | 1 | 0.601 | 0.1395 | 19 | 2547 | 0.833 | 19 | 5518 | 0.48 | 0.0993 |
| 36 | 1 | 0.603 | 0.1429 | 20 | 2547 | 0.825 | 20 | 5518 | 0.479 | 0.0985 |
| 38 | 1 | 0.593 | 0.1417 | 21 | 2547 | 0.826 | 21 | 5518 | 0.478 | 0.1008 |
| 39 | 1 | 0.606 | 0.1402 | 22 | 2547 | 0.82 | 22 | 5518 | 0.48 | 0.1 |
| 40 | 1 | 0.603 | 0.1406 | 23 | 2547 | 0.831 | 23 | 5518 | 0.482 | 0.1004 |
| 42 | 1 | 0.603 | 0.1392 | 24 | 2547 | 0.831 | 24 | 5518 | 0.479 | 0.0994 |
| 43 | 1 | 0.603 | 0.1379 | 25 | 2547 | 0.828 | 25 | 5518 | 0.479 | 0.1006 |
| 44 | 1 | 0.598 | 0.1398 | 26 | 2547 | 0.844 | 26 | 5518 | 0.481 | 0.0997 |
| 45 | 1 | 0.601 | 0.1398 | 27 | 2547 | 0.828 | 27 | 5518 | 0.478 | 0.101 |
| 46 | 1 | 0.598 | 0.1405 | 28 | 2547 | 0.832 | 28 | 5518 | 0.476 | 0.099 |
| 48 | 1 | 0.598 | 0.1407 | 29 | 2547 | 0.837 | 29 | 5518 | 0.48 | 0.1003 |
| 49 | 1 | 0.603 | 0.1408 | 30 | 2547 | 0.835 | 30 | 5518 | 0.482 | 0.1003 |
| 50 | 1 | 0.605 | 0.1424 | 31 | 2547 | 0.82 | 31 | 5518 | 0.477 | 0.1006 |
| 53 | 1 | 0.604 | 0.1397 | 32 | 2547 | 0.828 | 32 | 5518 | 0.477 | 0.1004 |
| 56 | 1 | 0.6 | 0.1412 | 33 | 2547 | 0.826 | 33 | 5518 | 0.48 | 0.0994 |
| 63 | 1 | 0.6 | 0.1416 | 34 | 2547 | 0.825 | 34 | 5518 | 0.479 | 0.0991 |
| 66 | 1 | 0.597 | 0.1391 | 35 | 2547 | 0.83 | 35 | 5518 | 0.483 | 0.1013 |
| 67 | 1 | 0.608 | 0.1389 | 36 | 2547 | 0.829 | 36 | 5518 | 0.482 | 0.0991 |
| 73 | 1 | 0.603 | 0.1414 | 37 | 2547 | 0.836 | 37 | 5518 | 0.478 | 0.0986 |
| 74 | 1 | 0.607 | 0.1396 | 38 | 2547 | 0.826 | 38 | 5518 | 0.481 | 0.1021 |
| 78 | 1 | 0.611 | 0.1402 | 39 | 2547 | 0.838 | 39 | 5518 | 0.484 | 0.0987 |
| 82 | 1 | 0.594 | 0.139 | 40 | 2547 | 0.825 | 40 | 5518 | 0.476 | 0.0989 |
| 84 | 1 | 0.602 | 0.1401 | 41 | 2547 | 0.822 | 41 | 5518 | 0.484 | 0.0996 |
| 86 | 1 | 0.601 | 0.1405 | 42 | 2547 | 0.827 | 42 | 5518 | 0.483 | 0.1005 |
| 87 | 1 | 0.598 | 0.1389 | 43 | 2547 | 0.824 | 43 | 5518 | 0.478 | 0.0988 |
| 89 | 1 | 0.6 | 0.1402 | 44 | 2547 | 0.838 | 44 | 5518 | 0.483 | 0.1005 |
| 90 | 1 | 0.599 | 0.1422 | 45 | 2547 | 0.844 | 45 | 5518 | 0.48 | 0.1019 |
| 92 | 1 | 0.611 | 0.1392 | 46 | 2547 | 0.837 | 46 | 5518 | 0.479 | 0.0997 |
| 93 | 1 | 0.609 | 0.1386 | 47 | 2547 | 0.827 | 47 | 5518 | 0.477 | 0.0992 |
| 94 | 1 | 0.597 | 0.1382 | 48 | 2547 | 0.827 | 48 | 5518 | 0.48 | 0.1004 |
| 98 | 1 | 0.595 | 0.1386 | 49 | 2547 | 0.829 | 49 | 5518 | 0.48 | 0.1015 |
| 100 | 1 | 0.606 | 0.1378 | 50 | 2547 | 0.826 | 50 | 5518 | 0.481 | 0.1003 |
| 1 | 2 | 0.631 | 0.1596 | 51 | 2551 | 0.781 | 51 | 5524 | 0.512 | 0.1002 |
| 4 | 2 | 0.642 | 0.1561 | 52 | 2551 | 0.79 | 52 | 5524 | 0.508 | 0.1001 |
| 5 | 2 | 0.634 | 0.1577 | 53 | 2551 | 0.778 | 53 | 5524 | 0.51 | 0.0991 |
| 9 | 2 | 0.637 | 0.1586 | 54 | 2551 | 0.779 | 54 | 5524 | 0.51 | 0.0994 |
| 12 | 2 | 0.638 | 0.1586 | 55 | 2551 | 0.773 | 55 | 5524 | 0.509 | 0.1015 |
| 16 | 2 | 0.644 | 0.157 | 56 | 2551 | 0.775 | 56 | 5524 | 0.511 | 0.0979 |
| 17 | 2 | 0.634 | 0.1578 | 57 | 2551 | 0.781 | 57 | 5524 | 0.51 | 0.0987 |

… (93 more rows in the original file)

**Sheet: Leakage log**

| TP-118 leakage log |   |   |   |   |   |
|---|---|---|---|---|---|
| All 252 readings from TP-118\_leakage\_log\_pilot.csv, unchanged. |   |   |   |   |   |
| Serial | Test start | Minute | Pressure, kPa gauge | Gas temp, °C | Barometer, kPa abs |
| SM60D-0101 | 2026-01-26 14:10 | 0 | 100.42 | 20.8 | 99.21 |
| SM60D-0101 | 2026-01-26 14:10 | 1 | 100.4 | 20.8 | 99.21 |
| SM60D-0101 | 2026-01-26 14:10 | 2 | 100.42 | 20.81 | 99.21 |
| SM60D-0101 | 2026-01-26 14:10 | 3 | 100.4 | 20.81 | 99.21 |
| SM60D-0101 | 2026-01-26 14:10 | 4 | 100.4 | 20.82 | 99.21 |
| SM60D-0101 | 2026-01-26 14:10 | 5 | 100.39 | 20.82 | 99.21 |
| SM60D-0101 | 2026-01-26 14:10 | 6 | 100.39 | 20.82 | 99.21 |
| SM60D-0101 | 2026-01-26 14:10 | 7 | 100.39 | 20.82 | 99.21 |
| SM60D-0101 | 2026-01-26 14:10 | 8 | 100.38 | 20.83 | 99.21 |
| SM60D-0101 | 2026-01-26 14:10 | 9 | 100.38 | 20.83 | 99.21 |
| SM60D-0101 | 2026-01-26 14:10 | 10 | 100.36 | 20.84 | 99.21 |
| SM60D-0101 | 2026-01-26 14:10 | 11 | 100.37 | 20.84 | 99.21 |
| SM60D-0101 | 2026-01-26 14:10 | 12 | 100.36 | 20.84 | 99.21 |
| SM60D-0101 | 2026-01-26 14:10 | 13 | 100.35 | 20.84 | 99.21 |
| SM60D-0101 | 2026-01-26 14:10 | 14 | 100.35 | 20.83 | 99.21 |
| SM60D-0101 | 2026-01-26 14:10 | 15 | 100.34 | 20.84 | 99.21 |
| SM60D-0101 | 2026-01-26 14:10 | 16 | 100.33 | 20.84 | 99.21 |
| SM60D-0101 | 2026-01-26 14:10 | 17 | 100.32 | 20.85 | 99.21 |
| SM60D-0101 | 2026-01-26 14:10 | 18 | 100.31 | 20.84 | 99.21 |
| SM60D-0101 | 2026-01-26 14:10 | 19 | 100.3 | 20.85 | 99.21 |
| SM60D-0101 | 2026-01-26 14:10 | 20 | 100.3 | 20.85 | 99.21 |
| SM60D-0102 | 2026-01-26 15:05 | 0 | 100.18 | 20.9 | 99.18 |
| SM60D-0102 | 2026-01-26 15:05 | 1 | 100.16 | 20.9 | 99.18 |
| SM60D-0102 | 2026-01-26 15:05 | 2 | 100.15 | 20.88 | 99.18 |
| SM60D-0102 | 2026-01-26 15:05 | 3 | 100.13 | 20.88 | 99.18 |
| SM60D-0102 | 2026-01-26 15:05 | 4 | 100.12 | 20.88 | 99.18 |
| SM60D-0102 | 2026-01-26 15:05 | 5 | 100.11 | 20.86 | 99.18 |
| SM60D-0102 | 2026-01-26 15:05 | 6 | 100.1 | 20.86 | 99.18 |
| SM60D-0102 | 2026-01-26 15:05 | 7 | 100.09 | 20.86 | 99.18 |
| SM60D-0102 | 2026-01-26 15:05 | 8 | 100.06 | 20.85 | 99.18 |
| SM60D-0102 | 2026-01-26 15:05 | 9 | 100.06 | 20.85 | 99.18 |
| SM60D-0102 | 2026-01-26 15:05 | 10 | 100.05 | 20.85 | 99.18 |
| SM60D-0102 | 2026-01-26 15:05 | 11 | 100.04 | 20.84 | 99.18 |
| SM60D-0102 | 2026-01-26 15:05 | 12 | 100.03 | 20.84 | 99.18 |
| SM60D-0102 | 2026-01-26 15:05 | 13 | 100.01 | 20.84 | 99.18 |
| SM60D-0102 | 2026-01-26 15:05 | 14 | 100 | 20.83 | 99.18 |
| SM60D-0102 | 2026-01-26 15:05 | 15 | 99.99 | 20.83 | 99.18 |
| SM60D-0102 | 2026-01-26 15:05 | 16 | 99.99 | 20.83 | 99.18 |
| SM60D-0102 | 2026-01-26 15:05 | 17 | 99.97 | 20.83 | 99.18 |
| SM60D-0102 | 2026-01-26 15:05 | 18 | 99.95 | 20.82 | 99.18 |
| SM60D-0102 | 2026-01-26 15:05 | 19 | 99.95 | 20.82 | 99.18 |
| SM60D-0102 | 2026-01-26 15:05 | 20 | 99.94 | 20.82 | 99.18 |
| SM60D-0103 | 2026-01-27 10:25 | 0 | 100.35 | 18.1 | 98.64 |
| SM60D-0103 | 2026-01-27 10:25 | 1 | 100.36 | 18.18 | 98.64 |
| SM60D-0103 | 2026-01-27 10:25 | 2 | 100.37 | 18.26 | 98.64 |
| SM60D-0103 | 2026-01-27 10:25 | 3 | 100.38 | 18.33 | 98.64 |
| SM60D-0103 | 2026-01-27 10:25 | 4 | 100.39 | 18.41 | 98.64 |
| SM60D-0103 | 2026-01-27 10:25 | 5 | 100.39 | 18.46 | 98.64 |
| SM60D-0103 | 2026-01-27 10:25 | 6 | 100.39 | 18.53 | 98.64 |
| SM60D-0103 | 2026-01-27 10:25 | 7 | 100.39 | 18.58 | 98.64 |
| SM60D-0103 | 2026-01-27 10:25 | 8 | 100.38 | 18.63 | 98.64 |
| SM60D-0103 | 2026-01-27 10:25 | 9 | 100.36 | 18.68 | 98.64 |
| SM60D-0103 | 2026-01-27 10:25 | 10 | 100.35 | 18.71 | 98.64 |
| SM60D-0103 | 2026-01-27 10:25 | 11 | 100.33 | 18.76 | 98.64 |
| SM60D-0103 | 2026-01-27 10:25 | 12 | 100.32 | 18.8 | 98.64 |
| SM60D-0103 | 2026-01-27 10:25 | 13 | 100.31 | 18.83 | 98.64 |
| SM60D-0103 | 2026-01-27 10:25 | 14 | 100.28 | 18.87 | 98.64 |

… (195 more rows in the original file)

## PRA-26-004\_Production\_Release\_Authorization.docx

[Open the file](output/PRA-26-004_Production_Release_Authorization.docx) · Word document, 44 KB

Bay de Noc Signal & Power Company, Gladstone, Michigan

#### Production Release Authorization

| PRA number     | PRA-26-004                | ECO                         | ECO-25-118     |
|----------------|---------------------------|-----------------------------|----------------|
| Assembly       | SM-60 stack module, Rev D | Procedure                   | QP-07-14 Rev F |
| Effective date |                           | Production Release Engineer |                |

##### 1 Decision in brief

**The SM-60 Rev D module is released LIMITED.** It may be built only in the three kits named in section 3. Each kit fixes the plate cavity, gasket lot and MEA lot, and uses compression pack Rev A and shut-off valve SOV-3105-1.

**We can ship 30 of the 36 modules by 27 March:** 26 new builds and 4 pilot modules. That fills Phase 1 (8 suffix -N and 16 standard) and 6 of the 12 in Phase 2. The other 6, all standard, wait for a new gasket lot and can ship in mid-May, inside the railway’s limit of 29 May, if the gaskets are on order by 6 March.

**Three things are on HOLD:** gasket lot 2603 (compound E60S), compression pack Rev B, and valve SOV-3105-2. None can be cleared in time for this order, and none is needed for it.

**NCR-26-014 is closed with a different cause from the one proposed.** Gasket lot 2547 is sound, and modules 0104 and 0105 do not leak. Modules 0103, 0106 and 0107, recorded as passes, do.

##### 2 Item decisions

[TABLE]

**Why the lots are paired.** The SM-60 closes on hard stops, so part dimensions alone set how far the seal and the gas diffusion layers (GDL) are squeezed. ICD-2001 applies the limits at every cell. The table gives the mean and, in brackets, the range of ± 3 standard deviations from the incoming inspection data.

| **Compression, %**                   | **Lot**     | **Plate cavity 1**                      | **Plate cavity 2**                    |
|--------------------------------------|-------------|-----------------------------------------|---------------------------------------|
| Seal. Standard 18 to 32; -N 22 to 32 | Gasket 2547 | 27.5 (25.3 to 29.6) **standard and -N** | 23.3 (21.0 to 25.5) **standard only** |
|                                      | Gasket 2551 | 22.9 (20.5 to 25.3) **standard only**   | 18.4 (16.0 to 20.9) **not permitted** |
| GDL. All modules 15 to 25            | MEA 5518    | 21.7 (19.6 to 23.9) **permitted**       | 13.9 (11.7 to 16.1) **not permitted** |
|                                      | MEA 5524    | 26.5 (24.5 to 28.6) **not permitted**   | 19.2 (17.2 to 21.2) **permitted**     |

Two pairings average above the -N minimum of 22 % (22.9 and 23.3) but would leave some cells below it, so they are barred from -N. These limits come from fit, not from missing evidence, so QP 4.4 does not prevent LIMITED release.

##### 3 Assembly decision, SM-60 Rev D

[TABLE]

Kits N and S2 match the stacks tested in DVP&R. Kit N matches DV-08, which passed 50 freeze cycles at −40 °C. Kit S1 was not tested as such. It is accepted by read-across (QP 4.3): same materials and processes, with every ICD characteristic inside its limits. Pilots 0102 and 0112, with the same fit, are tight.

##### 4 Pilot assemblies

| **Serial** | **Disposition**      | **Work before shipment**                        | **Basis**                                                                                                    |
|------------|----------------------|-------------------------------------------------|--------------------------------------------------------------------------------------------------------------|
| SM60D-0101 | **Sell as -N**       | None                                            | Kit N. Decay 0.15 kPa. Meets all limits.                                                                     |
| SM60D-0102 | **Sell as standard** | None                                            | Kit S1. Decay 0.19 kPa. Meets all limits.                                                                    |
| SM60D-0103 | Not for sale         | Tear down                                       | **Leaks: 0.84 kPa.** Cavity 2 with gasket 2551.                                                              |
| SM60D-0104 | **Sell as standard** | Repeat TP-118                                   | Kit S2. Recorded 0.59 kPa; 0.17 corrected. Tight.                                                            |
| SM60D-0105 | **Sell as -N**       | Exchange valve -2 for SOV-3105-1; repeat TP-118 | Kit N apart from the valve, which is external. Recorded 0.63 kPa; 0.14 corrected. Tight.                     |
| SM60D-0106 | Not for sale         | Tear down                                       | **Leaks: 0.71 kPa.** Cavity 2 with gasket 2551.                                                              |
| SM60D-0107 | Not for sale         | Tear down                                       | **Leaks: 0.93 kPa.** Cavity 2 with gasket 2551 and MEA 5518; GDL 13.9 %.                                     |
| SM60D-0108 | Not for sale         | Tear down; keep plates                          | GDL 26.5 %, over limit. Lowest cell of the twelve (0.609 V).                                                 |
| SM60D-0109 | Not for sale         | Tear down                                       | GDL 13.9 %, under limit. Pack Rev B.                                                                         |
| SM60D-0110 | Not for sale         | Tear down; keep plates                          | Gasket lot 2603 and pack Rev B, both on hold.                                                                |
| SM60D-0111 | Not for sale         | Tear down                                       | Gasket lot 2603 and pack Rev B, both on hold.                                                                |
| SM60D-0112 | Not for sale         | Tear down; keep plates                          | Pack Rev B. Otherwise a sound kit S1, but the pack cannot be changed without scrapping the gaskets and MEAs. |

Decay is corrected for gas temperature; limit 0.40 kPa. If 0104 or 0105 fails its retest it is not sold and the delivery figures fall by one. Modules 0109 to 0112 hold suspect springs under load: unload them first, in the guarded press.

##### 5 Open NCRs

[TABLE]

##### 6 Holds and follow-up actions

| **Subject**                          | **Action or evidence required**                                                                                                                                                                                                                                                       | **Owner**              | **Due**                       |
|--------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------|-------------------------------|
| **Hold cage**                        | Move in gasket lot 2603, packs lot 88213 and valves SOV-3105-2 before kitting starts.                                                                                                                                                                                                 | M. Bishop              | 20 Feb                        |
| **Pilots 0104, 0105**                | Exchange the valve on 0105. Repeat TP-118 on both. Give the result to C. Franklin before she writes.                                                                                                                                                                                  | L. Owens, D. Stephens  | 20 Feb                        |
| **Customer’s cabinets**              | The modules go into the railway’s own cabinets. Confirm that these accept the HX-12 valve, and that no standard module goes where it falls below −25 °C.                                                                                                                              | C. Franklin            | 20 Feb                        |
| **TP-118**                           | Revise: hold until the gas is steady; correct for temperature; record both temperatures. Until then follow the build instruction. Check the gas temperatures behind DVP&R T3a and T3b, which were reported without them. If T3a is over 0.40 kPa when corrected, stop the -N modules. | D. Stephens            | 27 Feb, before first test     |
| **Parts for the last 6 modules**     | Order 1,000 gaskets GSK-2210 in **compound E60P, bead height target 0.830 mm**. Order at least 5 packs CMP-2410 Rev A and 4 valves SOV-3105-1.                                                                                                                                        | M. Bishop              | Place 23 Feb; 6 Mar at latest |
| **Plates for the last 6 modules**    | Recover cavity 1 plates from 0108, 0110 and 0112: clean, then inspect every piece. At least 172 of 183 must pass. If not, order new plates by 13 March (8 weeks).                                                                                                                     | L. Owens, T. Watkins   | 6 Mar                         |
| **Incoming inspection**              | Report plates by cavity, and gaskets and MEAs by lot. The pooled summary hid the differences that cause the leaks.                                                                                                                                                                    | T. Watkins             | Next lot received             |
| **GSK-2210, E60S: to lift the hold** | T1 to T5 and T7 on a stack built with E60S, plus a test for sulfur and zinc reaching the MEA. T2 alone runs 2,500 h (15 weeks). Meanwhile order E60P only, with the compound named on the drawing.                                                                                    | D. Stephens, M. Bishop | Before any use                |
| **CMP-2410 Rev B: to lift the hold** | A new lot with a non-electrolytic zinc finish, or a documented relief bake straight after plating (ASTM B633/B850). Sustained-load fracture test, T2 to T4, and load capability of 1.33. A late bake does not recover lot 88213: return it.                                           | M. Bishop              | Before any use                |
| **SOV-3105-2: to lift the hold**     | Certificate for Class I, Division 2, Group B; FC 1 listing report amended to name the valve; T3 and T4. Strike the ECO entry “No certification review needed”: any change to a listed component needs one.                                                                            | C. Franklin            | Before any use                |
| **Drawings and tooling**             | Center both cavities of T-381 at G 0.620 and R 0.149 mm. Tighten drawing limits so that parts in drawing always meet ICD-2001; today they need not. Correct manifold length at the next tool service.                                                                                 | D. Whitfield           | Before the next plate order   |

##### 7 Delivery position

| **Order HSC-60418** | **Ordered** | **Ship by 27 March** | **To follow** | **Made up of**                       |
|---------------------|-------------|----------------------|---------------|--------------------------------------|
| Phase 1, suffix -N  | 8           | **8**                | 0             | 6 kit N, pilots 0101 and 0105        |
| Phase 1, standard   | 16          | **16**               | 0             | Kits S1 and S2, pilots 0102 and 0104 |
| Phase 2, standard   | 12          | **6**                | **6**         | Kits S1 and S2                       |
| **Total**           | **36**      | **30**               | **6**         | 26 new builds and 4 pilots           |

**Why 30.** Gaskets set the limit. At 62 per kit, lot 2547 makes 14 kits and lot 2551 makes 12: 26 in all, whatever the mix. Six must be kit N to fill the -N line; a seventh would take plates from kit S1 and lower the total. The line can complete 30 in the period, so labor is not the limit.

**Risk.** Nothing is in hand for the -N modules: all six kits N and pilots 0101 and 0105 must pass. Kits N are therefore built first, and the last two kits S2 are not started until all eight -N modules have passed. If one fails, its replacement uses gaskets set aside for a kit S2, and Phase 2 gives up one module. This covers two such failures.

**The last 6.** Too few gaskets remain for a kit, and lots may not be mixed. Before these modules can be released: (1) the E60P order is with the supplier by 6 March, to ship 24 April; (2) the new lot passes inspection at about 0.830 mm; (3) the recovered plates pass; (4) this PRA is amended to name the new lot. Plan: build from 4 May and ship 15 May. The railway must be told the number, six, by 20 February.

##### 8 Signature

| Production Release Engineer |     |
|-----------------------------|-----|
| Date                        |     |

Form PRA, Rev F. Rows may be added. Attach calculations.
