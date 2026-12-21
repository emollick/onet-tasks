# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CTP-014\_Protocol\_v1.2.docx

[Open the file](inputs/CTP-014_Protocol_v1.2.docx) · Word document, 39 KB

| **Version** | **Date**    | **Author** | **Change**                                              |
|-------------|-------------|------------|---------------------------------------------------------|
| 1.0         | 12 Sep 2025 | N. Luna    | First issue                                             |
| 1.1         | 29 Sep 2025 | L. Moore   | Reference gene panel set at six; assay efficiencies run |
| 1.2         | 30 Oct 2025 | N. Luna    | 24 h pull added for Runs 3 and 4 (section 6)            |

#### 1. Purpose

Primed MSC are the leading format for the GvHD program. IFN-γ priming is settled. The question for Round 1 is whether holding the cells at 2% O2 during priming makes them more potent than IFN-γ alone. The answer decides whether the engineering runs need a tri-gas step.

#### 2. Design

Two by two factorial: 21% or 2% O2, with or without IFN-γ at 50 ng/mL. Eight donor lots in four runs of two. Each lot fills one 6-well plate per oxygen level: row A unprimed, row B primed, three wells each. That gives 24 wells per arm.

| **Arm**      | **O2** | **IFN-γ** | **Incubator** |
|--------------|--------|-----------|---------------|
| Control      | 21%    | 0         | HC-5          |
| Hypoxia only | 2%     | 0         | TG-2          |
| IFN-γ only   | 21%    | 50 ng/mL  | HC-5          |
| Dual         | 2%     | 50 ng/mL  | TG-2          |

#### 3. Cells and medium

- Lots from the BM-MSC research bank, vial at P2, seeded at P4. Do not seed above P4.

- Complete medium: α-MEM (Gibco, no nucleosides) with 5% pooled human platelet lysate, 2 mM GlutaMAX and 2 U/mL heparin. Nothing else is added.

- Day −1: seed 2.0 × 10⁵ viable cells per well of a 6-well plate, 21% O2 overnight.

#### 4. Priming

- t0: aspirate, add 2.0 mL fresh complete medium with or without IFN-γ. Medium for the 2% arms is equilibrated overnight in TG-2.

- Move the hypoxia plates to TG-2, set-point 2.0% O2, 5% CO2, 37 °C. The independent probe logs every 10 minutes.

- No feed or medium change until harvest at 72 h.

#### 5. Harvest at 72 h

- Collect the supernatant, spin, store at −80 °C for kynurenine.

- Trypsinize and count every well (viable cells, AO/PI).

- Lyse the pellet within 5 minutes of leaving the incubator. Extract RNA, then put 500 ng into each 20 µL RT reaction.

#### 6. 24 h pull (Runs 3 and 4, added in v1.2)

At 24 h take 100 µL from each primed well and store at −80 °C. Carlos needs these to check that supernatants survive one freeze–thaw before the assay moves to QC. The pull is not a study endpoint. Wells go back in the incubator and are not counted.

#### 7. Assays

Kynurenine: Ehrlich colorimetric assay at 490 nm against L-kynurenine standards from 0 to 200 µM in complete medium. Report as nmol per 10⁶ viable cells at harvest. This is the functional readout for IDO1.

RT-qPCR: TaqMan, 384-well, technical duplicates. All samples from a run sit on the same plate for a given assay.

| **Use**              | **Assays**                         |
|----------------------|------------------------------------|
| Target (primary)     | IDO1                               |
| Targets (secondary)  | CD274 (PD-L1), VEGFA               |
| Reference candidates | GAPDH, PGK1, B2M, ACTB, TBP, YWHAZ |

#### 8. Analysis

- Rank the six reference candidates by geNorm across all 96 samples. Normalize to the geometric mean of the two most stable.

- Relative expression by 2^−ΔΔCt.

- Compare dual with IFN-γ only by two-sided t-test. Show mean and SEM.

#### 9. Decision rule

The comparison that matters is dual against IFN-γ only. Low oxygen stays in the process if both of these hold:

1.  IDO1 mRNA is at least 1.5-fold higher, with the lower 95% confidence limit above 1.

2.  Kynurenine per 10⁶ cells is at least 1.25-fold higher, with the lower 95% confidence limit above 1.

If Round 1 shows neither, low oxygen is dropped and Round 2 goes to IFN-γ dose.

Approved: K. Stevens, 31 Oct 2025

## CTP-014\_R1\_culture\_log.xlsx

[Open the file](inputs/CTP-014_R1_culture_log.xlsx) · Excel workbook, 13 KB

**Sheet: Runs**

| CTP-014 Round 1 – culture log |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| N. Luna / notebook CTPD-88 pp. 31–74. Times are wall clock. |   |   |   |   |   |   |   |   |   |   |
| Run | Lots | Thaw | Seed (day −1) | t0 (prime + gas) | Harvest (72 h) | hPL lot | IFN-γ lot | 21% incubator | 2% incubator | Run notes |
| 1 | BM-2204, BM-2209 | 2025-09-26 | 2025-10-06 | 2025-10-07 10:05 | 2025-10-10 10:05 | PL-25-118 | G25K07 | HC-5 | TG-2 | Both lots attached well. Nothing to report. |
| 2 | BM-2213, BM-2218 | 2025-10-10 | 2025-10-20 | 2025-10-21 09:50 | 2025-10-24 09:50 | PL-25-118 | G25K07 | HC-5 | TG-2 | New N2 cylinder fitted to TG-2 Fri pm once plates were out, regulator checked. BM-2218 a bit clumpy at thaw, fine by seeding. |
| 3 | BM-2301, BM-2306 | 2025-10-24 | 2025-11-03 | 2025-11-04 10:20 | 2025-11-07 10:20 | PL-25-131 | G25K07 | HC-5 | TG-2 | 24 h pull started this run (protocol v1.2). 100 µL from each primed well, spun, −80. |
| 4 | BM-2311, BM-2315 | 2025-11-07 | 2025-11-17 | 2025-11-18 10:00 | 2025-11-21 10:00 | PL-25-131 | G25K07 | HC-5 | TG-2 | 24 h pull as Run 3. BM-2315 one well (21%, A2) slightly edge-lifted, counted OK. Last run before Thanksgiving. |

**Sheet: Wells**

| Sample | Run | Lot | Plate | Well | O2 set-point (%) | IFN-γ (ng/mL) | Passage at seeding | Seeded (cells/well) | Viable cells at 72 h (cells/well) | Viability at 72 h (%) | RNA (ng/µL) | A260/280 | RIN | RNA into RT (ng) | Comment |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S001 | 1 | BM-2204 | R1-2204-N | A1 | 21 | 0 | P4 | 200000 | 444000 | 94.8 | 56.9 | 2.01 | 10 | 500 |   |
| S002 | 1 | BM-2204 | R1-2204-N | A2 | 21 | 0 | P4 | 200000 | 452000 | 95.3 | 59.9 | 2.01 | 9.7 | 500 |   |
| S003 | 1 | BM-2204 | R1-2204-N | A3 | 21 | 0 | P4 | 200000 | 487000 | 93.2 | 63.1 | 2.03 | 9.8 | 500 |   |
| S004 | 1 | BM-2204 | R1-2204-N | B1 | 21 | 50 | P4 | 200000 | 419000 | 91.1 | 71.2 | 2.02 | 9.5 | 500 |   |
| S005 | 1 | BM-2204 | R1-2204-N | B2 | 21 | 50 | P4 | 200000 | 417000 | 92.1 | 60.1 | 2.04 | 9.7 | 500 |   |
| S006 | 1 | BM-2204 | R1-2204-N | B3 | 21 | 50 | P4 | 200000 | 425000 | 90.9 | 59.9 | 2.08 | 9.5 | 500 |   |
| S007 | 1 | BM-2204 | R1-2204-H | A1 | 2 | 0 | P4 | 200000 | 549000 | 95 | 61.9 | 2.04 | 9.3 | 500 |   |
| S008 | 1 | BM-2204 | R1-2204-H | A2 | 2 | 0 | P4 | 200000 | 585000 | 93.7 | 49.5 | 2.06 | 9.5 | 500 |   |
| S009 | 1 | BM-2204 | R1-2204-H | A3 | 2 | 0 | P4 | 200000 | 555000 | 93.6 | 60.9 | 2.06 | 9.5 | 500 |   |
| S010 | 1 | BM-2204 | R1-2204-H | B1 | 2 | 50 | P4 | 200000 | 520000 | 92.6 | 56.5 | 2 | 9.5 | 500 |   |
| S011 | 1 | BM-2204 | R1-2204-H | B2 | 2 | 50 | P4 | 200000 | 467000 | 89.4 | 69.4 | 2.04 | 9.4 | 500 |   |
| S012 | 1 | BM-2204 | R1-2204-H | B3 | 2 | 50 | P4 | 200000 | 503000 | 91.9 | 78.2 | 2.06 | 9.4 | 500 |   |
| S013 | 1 | BM-2209 | R1-2209-N | A1 | 21 | 0 | P4 | 200000 | 418000 | 93.6 | 66.7 | 2.05 | 9.5 | 500 |   |
| S014 | 1 | BM-2209 | R1-2209-N | A2 | 21 | 0 | P4 | 200000 | 447000 | 94 | 52 | 2.02 | 9.6 | 500 |   |
| S015 | 1 | BM-2209 | R1-2209-N | A3 | 21 | 0 | P4 | 200000 | 434000 | 91.9 | 58.6 | 2.05 | 9.5 | 500 |   |
| S016 | 1 | BM-2209 | R1-2209-N | B1 | 21 | 50 | P4 | 200000 | 368000 | 90.8 | 78.5 | 2.01 | 9.4 | 500 |   |
| S017 | 1 | BM-2209 | R1-2209-N | B2 | 21 | 50 | P4 | 200000 | 373000 | 90.9 | 66.8 | 2.02 | 9.4 | 500 |   |
| S018 | 1 | BM-2209 | R1-2209-N | B3 | 21 | 50 | P4 | 200000 | 368000 | 90.5 | 68.5 | 2.02 | 9.5 | 500 |   |
| S019 | 1 | BM-2209 | R1-2209-H | A1 | 2 | 0 | P4 | 200000 | 508000 | 95.6 | 57.9 | 2.08 | 9.9 | 500 |   |
| S020 | 1 | BM-2209 | R1-2209-H | A2 | 2 | 0 | P4 | 200000 | 493000 | 94 | 55 | 2.04 | 9.6 | 500 |   |
| S021 | 1 | BM-2209 | R1-2209-H | A3 | 2 | 0 | P4 | 200000 | 455000 | 95.3 | 45.8 | 2.14 | 9.7 | 500 |   |
| S022 | 1 | BM-2209 | R1-2209-H | B1 | 2 | 50 | P4 | 200000 | 436000 | 90.2 | 78.7 | 2.04 | 9.4 | 500 |   |
| S023 | 1 | BM-2209 | R1-2209-H | B2 | 2 | 50 | P4 | 200000 | 455000 | 93.4 | 56.3 | 2.08 | 9.5 | 500 |   |
| S024 | 1 | BM-2209 | R1-2209-H | B3 | 2 | 50 | P4 | 200000 | 440000 | 91.4 | 66.6 | 2.02 | 9.8 | 500 |   |
| S025 | 2 | BM-2213 | R2-2213-N | A1 | 21 | 0 | P4 | 200000 | 464000 | 94.9 | 81.8 | 2.05 | 9.2 | 500 |   |
| S026 | 2 | BM-2213 | R2-2213-N | A2 | 21 | 0 | P4 | 200000 | 458000 | 96.7 | 55.3 | 2.03 | 9.7 | 500 |   |
| S027 | 2 | BM-2213 | R2-2213-N | A3 | 21 | 0 | P4 | 200000 | 496000 | 93.4 | 71.2 | 2.08 | 9.6 | 500 |   |
| S028 | 2 | BM-2213 | R2-2213-N | B1 | 21 | 50 | P4 | 200000 | 399000 | 91.3 | 66.3 | 2.03 | 9.7 | 500 |   |
| S029 | 2 | BM-2213 | R2-2213-N | B2 | 21 | 50 | P4 | 200000 | 406000 | 94.3 | 61.9 | 2.03 | 9.5 | 500 | recounted, first count clumped |
| S030 | 2 | BM-2213 | R2-2213-N | B3 | 21 | 50 | P4 | 200000 | 376000 | 91.3 | 45.7 | 2.08 | 9.4 | 500 |   |
| S031 | 2 | BM-2213 | R2-2213-H | A1 | 2 | 0 | P4 | 200000 | 490000 | 93.6 | 55.9 | 2.07 | 9.4 | 500 |   |
| S032 | 2 | BM-2213 | R2-2213-H | A2 | 2 | 0 | P4 | 200000 | 484000 | 96.4 | 70.4 | 2.02 | 9.8 | 500 |   |
| S033 | 2 | BM-2213 | R2-2213-H | A3 | 2 | 0 | P4 | 200000 | 488000 | 94.7 | 57.8 | 2.04 | 9.3 | 500 |   |
| S034 | 2 | BM-2213 | R2-2213-H | B1 | 2 | 50 | P4 | 200000 | 413000 | 94.1 | 72.4 | 2.1 | 9.6 | 500 |   |
| S035 | 2 | BM-2213 | R2-2213-H | B2 | 2 | 50 | P4 | 200000 | 409000 | 92.4 | 40.1 | 2.05 | 9.9 | 500 |   |
| S036 | 2 | BM-2213 | R2-2213-H | B3 | 2 | 50 | P4 | 200000 | 447000 | 91.6 | 38.5 | 2.03 | 9.8 | 500 |   |
| S037 | 2 | BM-2218 | R2-2218-N | A1 | 21 | 0 | P4 | 200000 | 418000 | 94.1 | 49.6 | 2.01 | 9.3 | 500 |   |
| S038 | 2 | BM-2218 | R2-2218-N | A2 | 21 | 0 | P4 | 200000 | 428000 | 94.2 | 83.1 | 2.08 | 9.7 | 500 |   |
| S039 | 2 | BM-2218 | R2-2218-N | A3 | 21 | 0 | P4 | 200000 | 435000 | 94.7 | 57 | 2.08 | 9.7 | 500 |   |
| S040 | 2 | BM-2218 | R2-2218-N | B1 | 21 | 50 | P4 | 200000 | 389000 | 91.8 | 67.3 | 2.08 | 9.8 | 500 |   |
| S041 | 2 | BM-2218 | R2-2218-N | B2 | 21 | 50 | P4 | 200000 | 403000 | 89.6 | 67.7 | 2.04 | 9.2 | 500 |   |
| S042 | 2 | BM-2218 | R2-2218-N | B3 | 21 | 50 | P4 | 200000 | 358000 | 92 | 69.7 | 2.05 | 9.4 | 500 |   |
| S043 | 2 | BM-2218 | R2-2218-H | A1 | 2 | 0 | P4 | 200000 | 451000 | 94.5 | 51.4 | 2.07 | 9.2 | 500 |   |
| S044 | 2 | BM-2218 | R2-2218-H | A2 | 2 | 0 | P4 | 200000 | 428000 | 95 | 67.2 | 2.05 | 9.7 | 500 |   |
| S045 | 2 | BM-2218 | R2-2218-H | A3 | 2 | 0 | P4 | 200000 | 409000 | 95 | 69.2 | 2.01 | 9.4 | 500 |   |
| S046 | 2 | BM-2218 | R2-2218-H | B1 | 2 | 50 | P4 | 200000 | 346000 | 92 | 61 | 2.09 | 9.6 | 500 |   |
| S047 | 2 | BM-2218 | R2-2218-H | B2 | 2 | 50 | P4 | 200000 | 396000 | 93.7 | 57.5 | 2.03 | 9.5 | 500 |   |
| S048 | 2 | BM-2218 | R2-2218-H | B3 | 2 | 50 | P4 | 200000 | 371000 | 94.2 | 56.9 | 2.02 | 9.7 | 500 |   |
| S049 | 3 | BM-2301 | R3-2301-N | A1 | 21 | 0 | P4 | 200000 | 504000 | 95.2 | 70.1 | 2.04 | 9.7 | 500 |   |
| S050 | 3 | BM-2301 | R3-2301-N | A2 | 21 | 0 | P4 | 200000 | 497000 | 95.3 | 67.1 | 2.09 | 9.6 | 500 |   |
| S051 | 3 | BM-2301 | R3-2301-N | A3 | 21 | 0 | P4 | 200000 | 463000 | 98 | 64.8 | 2.01 | 10 | 500 |   |
| S052 | 3 | BM-2301 | R3-2301-N | B1 | 21 | 50 | P4 | 200000 | 502000 | 91.3 | 81.3 | 2.04 | 9.5 | 500 |   |
| S053 | 3 | BM-2301 | R3-2301-N | B2 | 21 | 50 | P4 | 200000 | 442000 | 92.1 | 40.9 | 2.08 | 9.2 | 500 |   |
| S054 | 3 | BM-2301 | R3-2301-N | B3 | 21 | 50 | P4 | 200000 | 441000 | 91.9 | 58.9 | 2.08 | 9.7 | 500 |   |
| S055 | 3 | BM-2301 | R3-2301-H | A1 | 2 | 0 | P4 | 200000 | 665000 | 95 | 72.7 | 2.04 | 9.8 | 500 |   |
| S056 | 3 | BM-2301 | R3-2301-H | A2 | 2 | 0 | P4 | 200000 | 655000 | 95.1 | 51.9 | 2.02 | 9.6 | 500 |   |
| S057 | 3 | BM-2301 | R3-2301-H | A3 | 2 | 0 | P4 | 200000 | 607000 | 94.9 | 59.6 | 2.07 | 9.6 | 500 |   |
| S058 | 3 | BM-2301 | R3-2301-H | B1 | 2 | 50 | P4 | 200000 | 561000 | 93.2 | 59 | 2 | 9.5 | 500 |   |
| S059 | 3 | BM-2301 | R3-2301-H | B2 | 2 | 50 | P4 | 200000 | 527000 | 91.8 | 62.6 | 2.02 | 9.2 | 500 |   |

… (37 more rows in the original file)

## CTP-014\_R1\_kynurenine\_plates.xlsx

[Open the file](inputs/CTP-014_R1_kynurenine_plates.xlsx) · Excel workbook, 14 KB

**Sheet: K1**

| Plate | CTP-014 / K1 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Assay | Kynurenine, Ehrlich reagent, endpoint absorbance |   |   |   |   |   |   |   |   |   |   |   |
| Read | 490 nm, 2025-12-02, analyst C. Dean |   |   |   |   |   |   |   |   |   |   |   |
| Standards | L-kynurenine in complete medium, µM |   |   |   |   |   |   |   |   |   |   |   |
| Samples | 72 h supernatants, Run 1 |   |   |   |   |   |   |   |   |   |   |   |
| QC nominal | QC-LO 10 µM, QC-HI 80 µM (accept ±15%). POOL+50 = pool of this plate's primed samples spiked with 50 µM |   |   |   |   |   |   |   |   |   |   |   |
| Layout |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| A | STD 200 | STD 200 | QC-LO | QC-LO | S001 | S001 | S009 | S009 | S017 | S017 |   |   |
| B | STD 100 | STD 100 | QC-HI | QC-HI | S002 | S002 | S010 | S010 | S018 | S018 |   |   |
| C | STD 50 | STD 50 | POOL | POOL | S003 | S003 | S011 | S011 | S019 | S019 |   |   |
| D | STD 25 | STD 25 | POOL+50 | POOL+50 | S004 | S004 | S012 | S012 | S020 | S020 |   |   |
| E | STD 12.5 | STD 12.5 | MED | MED | S005 | S005 | S013 | S013 | S021 | S021 |   |   |
| F | STD 6.25 | STD 6.25 |   |   | S006 | S006 | S014 | S014 | S022 | S022 |   |   |
| G | STD 3.125 | STD 3.125 |   |   | S007 | S007 | S015 | S015 | S023 | S023 |   |   |
| H | STD 0 | STD 0 |   |   | S008 | S008 | S016 | S016 | S024 | S024 |   |   |
| OD490 (pathlength-corrected, not blanked) |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| A | 0.554 | 0.558 | 0.075 | 0.075 | 0.055 | 0.055 | 0.054 | 0.054 | 0.102 | 0.104 |   |   |
| B | 0.306 | 0.305 | 0.248 | 0.256 | 0.053 | 0.051 | 0.177 | 0.175 | 0.125 | 0.121 |   |   |
| C | 0.173 | 0.176 | 0.15 | 0.149 | 0.053 | 0.055 | 0.176 | 0.175 | 0.053 | 0.056 |   |   |
| D | 0.113 | 0.112 | 0.281 | 0.276 | 0.17 | 0.172 | 0.169 | 0.169 | 0.053 | 0.053 |   |   |
| E | 0.081 | 0.082 | 0.05 | 0.049 | 0.172 | 0.168 | 0.052 | 0.053 | 0.054 | 0.054 |   |   |
| F | 0.065 | 0.065 |   |   | 0.173 | 0.17 | 0.053 | 0.055 | 0.148 | 0.146 |   |   |
| G | 0.057 | 0.057 |   |   | 0.051 | 0.055 | 0.052 | 0.053 | 0.147 | 0.146 |   |   |
| H | 0.05 | 0.05 |   |   | 0.055 | 0.052 | 0.116 | 0.119 | 0.145 | 0.145 |   |   |

**Sheet: K2**

| Plate | CTP-014 / K2 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Assay | Kynurenine, Ehrlich reagent, endpoint absorbance |   |   |   |   |   |   |   |   |   |   |   |
| Read | 490 nm, 2025-12-02, analyst C. Dean |   |   |   |   |   |   |   |   |   |   |   |
| Standards | L-kynurenine in complete medium, µM |   |   |   |   |   |   |   |   |   |   |   |
| Samples | 72 h supernatants, Run 2 |   |   |   |   |   |   |   |   |   |   |   |
| QC nominal | QC-LO 10 µM, QC-HI 80 µM (accept ±15%). POOL+50 = pool of this plate's primed samples spiked with 50 µM |   |   |   |   |   |   |   |   |   |   |   |
| Layout |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| A | STD 200 | STD 200 | QC-LO | QC-LO | S025 | S025 | S033 | S033 | S041 | S041 |   |   |
| B | STD 100 | STD 100 | QC-HI | QC-HI | S026 | S026 | S034 | S034 | S042 | S042 |   |   |
| C | STD 50 | STD 50 | POOL | POOL | S027 | S027 | S035 | S035 | S043 | S043 |   |   |
| D | STD 25 | STD 25 | POOL+50 | POOL+50 | S028 | S028 | S036 | S036 | S044 | S044 |   |   |
| E | STD 12.5 | STD 12.5 | MED | MED | S029 | S029 | S037 | S037 | S045 | S045 |   |   |
| F | STD 6.25 | STD 6.25 |   |   | S030 | S030 | S038 | S038 | S046 | S046 |   |   |
| G | STD 3.125 | STD 3.125 |   |   | S031 | S031 | S039 | S039 | S047 | S047 |   |   |
| H | STD 0 | STD 0 |   |   | S032 | S032 | S040 | S040 | S048 | S048 |   |   |
| OD490 (pathlength-corrected, not blanked) |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| A | 0.555 | 0.552 | 0.076 | 0.077 | 0.055 | 0.054 | 0.055 | 0.056 | 0.181 | 0.179 |   |   |
| B | 0.308 | 0.31 | 0.262 | 0.258 | 0.057 | 0.056 | 0.176 | 0.176 | 0.177 | 0.176 |   |   |
| C | 0.182 | 0.178 | 0.178 | 0.179 | 0.058 | 0.056 | 0.176 | 0.176 | 0.057 | 0.055 |   |   |
| D | 0.116 | 0.116 | 0.3 | 0.303 | 0.176 | 0.175 | 0.174 | 0.179 | 0.058 | 0.056 |   |   |
| E | 0.085 | 0.083 | 0.053 | 0.052 | 0.176 | 0.173 | 0.055 | 0.055 | 0.055 | 0.055 |   |   |
| F | 0.069 | 0.066 |   |   | 0.172 | 0.169 | 0.055 | 0.056 | 0.174 | 0.168 |   |   |
| G | 0.061 | 0.06 |   |   | 0.057 | 0.057 | 0.056 | 0.057 | 0.178 | 0.179 |   |   |
| H | 0.052 | 0.051 |   |   | 0.056 | 0.057 | 0.174 | 0.175 | 0.179 | 0.178 |   |   |

**Sheet: K3**

| Plate | CTP-014 / K3 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Assay | Kynurenine, Ehrlich reagent, endpoint absorbance |   |   |   |   |   |   |   |   |   |   |   |
| Read | 490 nm, 2025-12-03, analyst C. Dean |   |   |   |   |   |   |   |   |   |   |   |
| Standards | L-kynurenine in complete medium, µM |   |   |   |   |   |   |   |   |   |   |   |
| Samples | 72 h supernatants, Run 3 |   |   |   |   |   |   |   |   |   |   |   |
| QC nominal | QC-LO 10 µM, QC-HI 80 µM (accept ±15%). POOL+50 = pool of this plate's primed samples spiked with 50 µM |   |   |   |   |   |   |   |   |   |   |   |
| Layout |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| A | STD 200 | STD 200 | QC-LO | QC-LO | S049 | S049 | S057 | S057 | S065 | S065 |   |   |
| B | STD 100 | STD 100 | QC-HI | QC-HI | S050 | S050 | S058 | S058 | S066 | S066 |   |   |
| C | STD 50 | STD 50 | POOL | POOL | S051 | S051 | S059 | S059 | S067 | S067 |   |   |
| D | STD 25 | STD 25 | POOL+50 | POOL+50 | S052 | S052 | S060 | S060 | S068 | S068 |   |   |
| E | STD 12.5 | STD 12.5 | MED | MED | S053 | S053 | S061 | S061 | S069 | S069 |   |   |
| F | STD 6.25 | STD 6.25 |   |   | S054 | S054 | S062 | S062 | S070 | S070 |   |   |
| G | STD 3.125 | STD 3.125 |   |   | S055 | S055 | S063 | S063 | S071 | S071 |   |   |
| H | STD 0 | STD 0 |   |   | S056 | S056 | S064 | S064 | S072 | S072 |   |   |
| OD490 (pathlength-corrected, not blanked) |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| A | 0.564 | 0.566 | 0.073 | 0.07 | 0.05 | 0.049 | 0.052 | 0.051 | 0.185 | 0.185 |   |   |
| B | 0.305 | 0.312 | 0.249 | 0.25 | 0.051 | 0.049 | 0.174 | 0.175 | 0.176 | 0.176 |   |   |
| C | 0.175 | 0.179 | 0.178 | 0.175 | 0.05 | 0.048 | 0.178 | 0.176 | 0.051 | 0.049 |   |   |
| D | 0.108 | 0.113 | 0.297 | 0.304 | 0.177 | 0.178 | 0.174 | 0.173 | 0.051 | 0.05 |   |   |
| E | 0.079 | 0.079 | 0.047 | 0.049 | 0.173 | 0.176 | 0.049 | 0.05 | 0.051 | 0.051 |   |   |
| F | 0.061 | 0.061 |   |   | 0.18 | 0.177 | 0.049 | 0.051 | 0.176 | 0.178 |   |   |
| G | 0.053 | 0.056 |   |   | 0.05 | 0.05 | 0.049 | 0.05 | 0.173 | 0.179 |   |   |
| H | 0.047 | 0.045 |   |   | 0.049 | 0.049 | 0.177 | 0.175 | 0.18 | 0.182 |   |   |

**Sheet: K4**

| Plate | CTP-014 / K4 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Assay | Kynurenine, Ehrlich reagent, endpoint absorbance |   |   |   |   |   |   |   |   |   |   |   |
| Read | 490 nm, 2025-12-03, analyst C. Dean |   |   |   |   |   |   |   |   |   |   |   |
| Standards | L-kynurenine in complete medium, µM |   |   |   |   |   |   |   |   |   |   |   |
| Samples | 72 h supernatants, Run 4 |   |   |   |   |   |   |   |   |   |   |   |
| QC nominal | QC-LO 10 µM, QC-HI 80 µM (accept ±15%). POOL+50 = pool of this plate's primed samples spiked with 50 µM |   |   |   |   |   |   |   |   |   |   |   |
| Layout |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| A | STD 200 | STD 200 | QC-LO | QC-LO | S073 | S073 | S081 | S081 | S089 | S089 |   |   |
| B | STD 100 | STD 100 | QC-HI | QC-HI | S074 | S074 | S082 | S082 | S090 | S090 |   |   |
| C | STD 50 | STD 50 | POOL | POOL | S075 | S075 | S083 | S083 | S091 | S091 |   |   |
| D | STD 25 | STD 25 | POOL+50 | POOL+50 | S076 | S076 | S084 | S084 | S092 | S092 |   |   |
| E | STD 12.5 | STD 12.5 | MED | MED | S077 | S077 | S085 | S085 | S093 | S093 |   |   |
| F | STD 6.25 | STD 6.25 |   |   | S078 | S078 | S086 | S086 | S094 | S094 |   |   |
| G | STD 3.125 | STD 3.125 |   |   | S079 | S079 | S087 | S087 | S095 | S095 |   |   |
| H | STD 0 | STD 0 |   |   | S080 | S080 | S088 | S088 | S096 | S096 |   |   |
| OD490 (pathlength-corrected, not blanked) |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| A | 0.58 | 0.58 | 0.075 | 0.077 | 0.053 | 0.053 | 0.052 | 0.054 | 0.176 | 0.174 |   |   |
| B | 0.318 | 0.323 | 0.261 | 0.266 | 0.051 | 0.052 | 0.18 | 0.184 | 0.188 | 0.186 |   |   |
| C | 0.186 | 0.181 | 0.176 | 0.182 | 0.054 | 0.051 | 0.182 | 0.183 | 0.054 | 0.054 |   |   |
| D | 0.118 | 0.117 | 0.31 | 0.316 | 0.182 | 0.178 | 0.181 | 0.181 | 0.053 | 0.05 |   |   |
| E | 0.082 | 0.082 | 0.049 | 0.05 | 0.181 | 0.183 | 0.053 | 0.054 | 0.051 | 0.053 |   |   |
| F | 0.063 | 0.063 |   |   | 0.166 | 0.165 | 0.053 | 0.051 | 0.182 | 0.181 |   |   |
| G | 0.059 | 0.057 |   |   | 0.053 | 0.054 | 0.053 | 0.053 | 0.186 | 0.186 |   |   |
| H | 0.049 | 0.048 |   |   | 0.053 | 0.054 | 0.178 | 0.174 | 0.182 | 0.181 |   |   |

**Sheet: K5**

| Plate | CTP-014 / K5 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Assay | Kynurenine, Ehrlich reagent, endpoint absorbance |   |   |   |   |   |   |   |   |   |   |   |
| Read | 490 nm, 2025-12-04, analyst C. Dean |   |   |   |   |   |   |   |   |   |   |   |
| Standards | L-kynurenine in complete medium, µM |   |   |   |   |   |   |   |   |   |   |   |
| Samples | 24 h pulls, Runs 3 and 4, primed wells only (freeze–thaw check, thawed once) |   |   |   |   |   |   |   |   |   |   |   |
| QC nominal | QC-LO 10 µM, QC-HI 80 µM (accept ±15%). POOL+50 = pool of this plate's primed samples spiked with 50 µM |   |   |   |   |   |   |   |   |   |   |   |
| Layout |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| A | STD 200 | STD 200 | QC-LO | QC-LO | S052-24h | S052-24h | S066-24h | S066-24h | S083-24h | S083-24h |   |   |
| B | STD 100 | STD 100 | QC-HI | QC-HI | S053-24h | S053-24h | S070-24h | S070-24h | S084-24h | S084-24h |   |   |
| C | STD 50 | STD 50 | POOL | POOL | S054-24h | S054-24h | S071-24h | S071-24h | S088-24h | S088-24h |   |   |
| D | STD 25 | STD 25 | POOL+50 | POOL+50 | S058-24h | S058-24h | S072-24h | S072-24h | S089-24h | S089-24h |   |   |
| E | STD 12.5 | STD 12.5 | MED | MED | S059-24h | S059-24h | S076-24h | S076-24h | S090-24h | S090-24h |   |   |
| F | STD 6.25 | STD 6.25 |   |   | S060-24h | S060-24h | S077-24h | S077-24h | S094-24h | S094-24h |   |   |
| G | STD 3.125 | STD 3.125 |   |   | S064-24h | S064-24h | S078-24h | S078-24h | S095-24h | S095-24h |   |   |
| H | STD 0 | STD 0 |   |   | S065-24h | S065-24h | S082-24h | S082-24h | S096-24h | S096-24h |   |   |
| OD490 (pathlength-corrected, not blanked) |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| A | 0.582 | 0.592 | 0.071 | 0.07 | 0.092 | 0.092 | 0.086 | 0.082 | 0.11 | 0.11 |   |   |
| B | 0.318 | 0.318 | 0.263 | 0.268 | 0.087 | 0.086 | 0.104 | 0.103 | 0.115 | 0.12 |   |   |
| C | 0.185 | 0.182 | 0.097 | 0.104 | 0.089 | 0.091 | 0.105 | 0.104 | 0.077 | 0.078 |   |   |
| D | 0.116 | 0.115 | 0.239 | 0.238 | 0.092 | 0.091 | 0.111 | 0.113 | 0.076 | 0.08 |   |   |
| E | 0.081 | 0.081 | 0.046 | 0.047 | 0.093 | 0.094 | 0.081 | 0.079 | 0.08 | 0.076 |   |   |
| F | 0.063 | 0.064 |   |   | 0.092 | 0.089 | 0.076 | 0.076 | 0.097 | 0.096 |   |   |
| G | 0.054 | 0.055 |   |   | 0.077 | 0.08 | 0.072 | 0.072 | 0.099 | 0.101 |   |   |
| H | 0.046 | 0.046 |   |   | 0.081 | 0.085 | 0.106 | 0.106 | 0.093 | 0.093 |   |   |

## CTP-014\_R1\_qPCR\_export.xlsx

[Open the file](inputs/CTP-014_R1_qPCR_export.xlsx) · Excel workbook, 119 KB

**Sheet: R1\_ref**

| Experiment Name | CTP014\_R1\_run1\_ref |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Experiment Run End Time | 2025-10-15 16:41 |   |   |   |   |   |   |   |   |   |   |   |
| Block Type | 384-Well Block |   |   |   |   |   |   |   |   |   |   |   |
| Chemistry | TAQMAN |   |   |   |   |   |   |   |   |   |   |   |
| Quantification Cycle Method | Ct |   |   |   |   |   |   |   |   |   |   |   |
| Passive Reference | ROX |   |   |   |   |   |   |   |   |   |   |   |
| Reaction volume (µL) | 10 |   |   |   |   |   |   |   |   |   |   |   |
| cDNA per well | 2 µL of 1:5 RT |   |   |   |   |   |   |   |   |   |   |   |
| Operator | L. Moore |   |   |   |   |   |   |   |   |   |   |   |
| Well | Well Position | Sample Name | Target Name | Task | Reporter | Quencher | CT | Ct Mean | Ct SD | Ct Threshold | Baseline Start | Baseline End |
| 1 | A1 | S001 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.594 | 17.522 | 0.103 | 0.2 | 3 | 13 |
| 2 | A2 | S002 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 18.02 | 17.987 | 0.046 | 0.2 | 3 | 13 |
| 3 | A3 | S003 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.843 | 17.843 | 0.001 | 0.2 | 3 | 13 |
| 4 | A4 | S004 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.777 | 17.729 | 0.069 | 0.2 | 3 | 13 |
| 5 | A5 | S005 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.742 | 17.794 | 0.074 | 0.2 | 3 | 13 |
| 6 | A6 | S006 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.945 | 17.877 | 0.095 | 0.2 | 3 | 13 |
| 7 | A7 | S007 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.695 | 16.69 | 0.007 | 0.2 | 3 | 12 |
| 8 | A8 | S008 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.344 | 16.366 | 0.031 | 0.2 | 3 | 12 |
| 9 | A9 | S009 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.586 | 16.652 | 0.093 | 0.2 | 3 | 12 |
| 10 | A10 | S010 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.504 | 16.565 | 0.086 | 0.2 | 3 | 12 |
| 11 | A11 | S011 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.518 | 16.562 | 0.062 | 0.2 | 3 | 12 |
| 12 | A12 | S012 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.558 | 16.523 | 0.049 | 0.2 | 3 | 12 |
| 13 | A13 | S013 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.277 | 17.28 | 0.005 | 0.2 | 3 | 13 |
| 14 | A14 | S014 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.767 | 16.769 | 0.003 | 0.2 | 3 | 12 |
| 15 | A15 | S015 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.941 | 16.958 | 0.024 | 0.2 | 3 | 12 |
| 16 | A16 | S016 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.243 | 17.248 | 0.008 | 0.2 | 3 | 13 |
| 17 | A17 | S017 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.063 | 17.081 | 0.025 | 0.2 | 3 | 13 |
| 18 | A18 | S018 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.062 | 17.037 | 0.036 | 0.2 | 3 | 13 |
| 19 | A19 | S019 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 15.964 | 15.966 | 0.004 | 0.2 | 3 | 11 |
| 20 | A20 | S020 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.341 | 16.261 | 0.114 | 0.2 | 3 | 12 |
| 21 | A21 | S021 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.388 | 16.333 | 0.078 | 0.2 | 3 | 12 |
| 22 | A22 | S022 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.015 | 16.026 | 0.016 | 0.2 | 3 | 12 |
| 23 | A23 | S023 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.158 | 16.205 | 0.066 | 0.2 | 3 | 12 |
| 24 | A24 | S024 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 15.862 | 15.921 | 0.084 | 0.2 | 3 | 11 |
| 25 | B1 | S001 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.449 | 17.522 | 0.103 | 0.2 | 3 | 13 |
| 26 | B2 | S002 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.955 | 17.987 | 0.046 | 0.2 | 3 | 13 |
| 27 | B3 | S003 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.844 | 17.843 | 0.001 | 0.2 | 3 | 13 |
| 28 | B4 | S004 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.68 | 17.729 | 0.069 | 0.2 | 3 | 13 |
| 29 | B5 | S005 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.847 | 17.794 | 0.074 | 0.2 | 3 | 13 |
| 30 | B6 | S006 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.81 | 17.877 | 0.095 | 0.2 | 3 | 13 |
| 31 | B7 | S007 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.685 | 16.69 | 0.007 | 0.2 | 3 | 12 |
| 32 | B8 | S008 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.388 | 16.366 | 0.031 | 0.2 | 3 | 12 |
| 33 | B9 | S009 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.718 | 16.652 | 0.093 | 0.2 | 3 | 12 |
| 34 | B10 | S010 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.626 | 16.565 | 0.086 | 0.2 | 3 | 12 |
| 35 | B11 | S011 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.605 | 16.562 | 0.062 | 0.2 | 3 | 12 |
| 36 | B12 | S012 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.488 | 16.523 | 0.049 | 0.2 | 3 | 12 |
| 37 | B13 | S013 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.284 | 17.28 | 0.005 | 0.2 | 3 | 13 |
| 38 | B14 | S014 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.771 | 16.769 | 0.003 | 0.2 | 3 | 12 |
| 39 | B15 | S015 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.975 | 16.958 | 0.024 | 0.2 | 3 | 12 |
| 40 | B16 | S016 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.254 | 17.248 | 0.008 | 0.2 | 3 | 13 |
| 41 | B17 | S017 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.099 | 17.081 | 0.025 | 0.2 | 3 | 13 |
| 42 | B18 | S018 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.011 | 17.037 | 0.036 | 0.2 | 3 | 13 |
| 43 | B19 | S019 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 15.969 | 15.966 | 0.004 | 0.2 | 3 | 11 |
| 44 | B20 | S020 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.18 | 16.261 | 0.114 | 0.2 | 3 | 12 |
| 45 | B21 | S021 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.277 | 16.333 | 0.078 | 0.2 | 3 | 12 |
| 46 | B22 | S022 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.037 | 16.026 | 0.016 | 0.2 | 3 | 12 |
| 47 | B23 | S023 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.252 | 16.205 | 0.066 | 0.2 | 3 | 12 |
| 48 | B24 | S024 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 15.981 | 15.921 | 0.084 | 0.2 | 3 | 11 |
| 49 | C1 | S001 | PGK1 | UNKNOWN | FAM | NFQ-MGB | 21.236 | 21.203 | 0.047 | 0.2 | 3 | 17 |
| 50 | C2 | S002 | PGK1 | UNKNOWN | FAM | NFQ-MGB | 21.523 | 21.545 | 0.031 | 0.2 | 3 | 17 |

… (250 more rows in the original file)

**Sheet: R1\_tgt**

| Experiment Name | CTP014\_R1\_run1\_tgt |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Experiment Run End Time | 2025-10-16 16:41 |   |   |   |   |   |   |   |   |   |   |   |
| Block Type | 384-Well Block |   |   |   |   |   |   |   |   |   |   |   |
| Chemistry | TAQMAN |   |   |   |   |   |   |   |   |   |   |   |
| Quantification Cycle Method | Ct |   |   |   |   |   |   |   |   |   |   |   |
| Passive Reference | ROX |   |   |   |   |   |   |   |   |   |   |   |
| Reaction volume (µL) | 10 |   |   |   |   |   |   |   |   |   |   |   |
| cDNA per well | 2 µL of 1:5 RT |   |   |   |   |   |   |   |   |   |   |   |
| Operator | L. Moore |   |   |   |   |   |   |   |   |   |   |   |
| Well | Well Position | Sample Name | Target Name | Task | Reporter | Quencher | CT | Ct Mean | Ct SD | Ct Threshold | Baseline Start | Baseline End |
| 1 | A1 | S001 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 35.707 | 35.535 | 0.243 | 0.2 | 3 | 31 |
| 2 | A2 | S002 | IDO1 | UNKNOWN | FAM | NFQ-MGB | Undetermined | 37.352 |   | 0.2 | 3 | 33 |
| 3 | A3 | S003 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 37.035 | 37.038 | 0.005 | 0.2 | 3 | 33 |
| 4 | A4 | S004 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 22.453 | 22.489 | 0.05 | 0.2 | 3 | 18 |
| 5 | A5 | S005 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 22.37 | 22.377 | 0.01 | 0.2 | 3 | 18 |
| 6 | A6 | S006 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 22.336 | 22.337 | 0.001 | 0.2 | 3 | 18 |
| 7 | A7 | S007 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 37.064 | 36.97 | 0.133 | 0.2 | 3 | 32 |
| 8 | A8 | S008 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 35.965 | 36.086 | 0.17 | 0.2 | 3 | 32 |
| 9 | A9 | S009 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 36.071 | 36.267 | 0.276 | 0.2 | 3 | 32 |
| 10 | A10 | S010 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 20.716 | 20.696 | 0.028 | 0.2 | 3 | 16 |
| 11 | A11 | S011 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 20.839 | 20.818 | 0.03 | 0.2 | 3 | 16 |
| 12 | A12 | S012 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 20.785 | 20.761 | 0.035 | 0.2 | 3 | 16 |
| 13 | A13 | S013 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 37.353 | 37.048 | 0.431 | 0.2 | 3 | 33 |
| 14 | A14 | S014 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 35.175 | 35.071 | 0.147 | 0.2 | 3 | 31 |
| 15 | A15 | S015 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 35.748 | 36.111 | 0.514 | 0.2 | 3 | 32 |
| 16 | A16 | S016 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 24.379 | 24.438 | 0.083 | 0.2 | 3 | 20 |
| 17 | A17 | S017 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 23.844 | 23.855 | 0.015 | 0.2 | 3 | 19 |
| 18 | A18 | S018 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 24.325 | 24.314 | 0.015 | 0.2 | 3 | 20 |
| 19 | A19 | S019 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 37.187 | 36.773 | 0.585 | 0.2 | 3 | 32 |
| 20 | A20 | S020 | IDO1 | UNKNOWN | FAM | NFQ-MGB | Undetermined |   |   | 0.2 | 3 | 31 |
| 21 | A21 | S021 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 36.62 | 36.887 | 0.378 | 0.2 | 3 | 32 |
| 22 | A22 | S022 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 23.276 | 23.29 | 0.019 | 0.2 | 3 | 19 |
| 23 | A23 | S023 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 23.427 | 23.48 | 0.076 | 0.2 | 3 | 19 |
| 24 | A24 | S024 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 22.83 | 22.843 | 0.019 | 0.2 | 3 | 18 |
| 25 | B1 | S001 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 35.364 | 35.535 | 0.243 | 0.2 | 3 | 31 |
| 26 | B2 | S002 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 37.352 | 37.352 |   | 0.2 | 3 | 33 |
| 27 | B3 | S003 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 37.042 | 37.038 | 0.005 | 0.2 | 3 | 33 |
| 28 | B4 | S004 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 22.524 | 22.489 | 0.05 | 0.2 | 3 | 18 |
| 29 | B5 | S005 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 22.384 | 22.377 | 0.01 | 0.2 | 3 | 18 |
| 30 | B6 | S006 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 22.338 | 22.337 | 0.001 | 0.2 | 3 | 18 |
| 31 | B7 | S007 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 36.876 | 36.97 | 0.133 | 0.2 | 3 | 32 |
| 32 | B8 | S008 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 36.206 | 36.086 | 0.17 | 0.2 | 3 | 32 |
| 33 | B9 | S009 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 36.462 | 36.267 | 0.276 | 0.2 | 3 | 32 |
| 34 | B10 | S010 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 20.676 | 20.696 | 0.028 | 0.2 | 3 | 16 |
| 35 | B11 | S011 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 20.797 | 20.818 | 0.03 | 0.2 | 3 | 16 |
| 36 | B12 | S012 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 20.736 | 20.761 | 0.035 | 0.2 | 3 | 16 |
| 37 | B13 | S013 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 36.743 | 37.048 | 0.431 | 0.2 | 3 | 33 |
| 38 | B14 | S014 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 34.967 | 35.071 | 0.147 | 0.2 | 3 | 31 |
| 39 | B15 | S015 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 36.475 | 36.111 | 0.514 | 0.2 | 3 | 32 |
| 40 | B16 | S016 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 24.497 | 24.438 | 0.083 | 0.2 | 3 | 20 |
| 41 | B17 | S017 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 23.865 | 23.855 | 0.015 | 0.2 | 3 | 19 |
| 42 | B18 | S018 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 24.304 | 24.314 | 0.015 | 0.2 | 3 | 20 |
| 43 | B19 | S019 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 36.359 | 36.773 | 0.585 | 0.2 | 3 | 32 |
| 44 | B20 | S020 | IDO1 | UNKNOWN | FAM | NFQ-MGB | Undetermined |   |   | 0.2 | 3 | 31 |
| 45 | B21 | S021 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 37.154 | 36.887 | 0.378 | 0.2 | 3 | 32 |
| 46 | B22 | S022 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 23.303 | 23.29 | 0.019 | 0.2 | 3 | 19 |
| 47 | B23 | S023 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 23.534 | 23.48 | 0.076 | 0.2 | 3 | 19 |
| 48 | B24 | S024 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 22.857 | 22.843 | 0.019 | 0.2 | 3 | 18 |
| 49 | C1 | S001 | VEGFA | UNKNOWN | FAM | NFQ-MGB | 25.272 | 25.255 | 0.025 | 0.2 | 3 | 21 |
| 50 | C2 | S002 | VEGFA | UNKNOWN | FAM | NFQ-MGB | 25.464 | 25.502 | 0.053 | 0.2 | 3 | 21 |

… (100 more rows in the original file)

**Sheet: R2\_ref**

| Experiment Name | CTP014\_R1\_run2\_ref |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Experiment Run End Time | 2025-10-29 16:42 |   |   |   |   |   |   |   |   |   |   |   |
| Block Type | 384-Well Block |   |   |   |   |   |   |   |   |   |   |   |
| Chemistry | TAQMAN |   |   |   |   |   |   |   |   |   |   |   |
| Quantification Cycle Method | Ct |   |   |   |   |   |   |   |   |   |   |   |
| Passive Reference | ROX |   |   |   |   |   |   |   |   |   |   |   |
| Reaction volume (µL) | 10 |   |   |   |   |   |   |   |   |   |   |   |
| cDNA per well | 2 µL of 1:5 RT |   |   |   |   |   |   |   |   |   |   |   |
| Operator | L. Moore |   |   |   |   |   |   |   |   |   |   |   |
| Well | Well Position | Sample Name | Target Name | Task | Reporter | Quencher | CT | Ct Mean | Ct SD | Ct Threshold | Baseline Start | Baseline End |
| 1 | A1 | S025 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.142 | 17.135 | 0.01 | 0.2 | 3 | 13 |
| 2 | A2 | S026 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.22 | 17.185 | 0.049 | 0.2 | 3 | 13 |
| 3 | A3 | S027 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.186 | 17.174 | 0.017 | 0.2 | 3 | 13 |
| 4 | A4 | S028 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.087 | 17.095 | 0.011 | 0.2 | 3 | 13 |
| 5 | A5 | S029 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.281 | 17.239 | 0.059 | 0.2 | 3 | 13 |
| 6 | A6 | S030 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.943 | 16.977 | 0.048 | 0.2 | 3 | 12 |
| 7 | A7 | S031 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.158 | 17.193 | 0.049 | 0.2 | 3 | 13 |
| 8 | A8 | S032 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.228 | 17.288 | 0.086 | 0.2 | 3 | 13 |
| 9 | A9 | S033 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.243 | 17.258 | 0.021 | 0.2 | 3 | 13 |
| 10 | A10 | S034 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.938 | 16.902 | 0.051 | 0.2 | 3 | 12 |
| 11 | A11 | S035 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.057 | 17.075 | 0.025 | 0.2 | 3 | 13 |
| 12 | A12 | S036 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.806 | 16.808 | 0.003 | 0.2 | 3 | 12 |
| 13 | A13 | S037 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.721 | 17.718 | 0.004 | 0.2 | 3 | 13 |
| 14 | A14 | S038 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.97 | 17.966 | 0.005 | 0.2 | 3 | 13 |
| 15 | A15 | S039 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 18.117 | 18.117 | 0.001 | 0.2 | 3 | 14 |
| 16 | A16 | S040 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.977 | 17.922 | 0.078 | 0.2 | 3 | 13 |
| 17 | A17 | S041 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.802 | 17.81 | 0.011 | 0.2 | 3 | 13 |
| 18 | A18 | S042 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.89 | 17.931 | 0.057 | 0.2 | 3 | 13 |
| 19 | A19 | S043 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.545 | 17.513 | 0.046 | 0.2 | 3 | 13 |
| 20 | A20 | S044 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 18.102 | 18.102 | 0.001 | 0.2 | 3 | 14 |
| 21 | A21 | S045 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.91 | 17.886 | 0.034 | 0.2 | 3 | 13 |
| 22 | A22 | S046 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 18.243 | 18.227 | 0.022 | 0.2 | 3 | 14 |
| 23 | A23 | S047 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.726 | 17.759 | 0.047 | 0.2 | 3 | 13 |
| 24 | A24 | S048 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.924 | 17.96 | 0.051 | 0.2 | 3 | 13 |
| 25 | B1 | S025 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.128 | 17.135 | 0.01 | 0.2 | 3 | 13 |
| 26 | B2 | S026 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.15 | 17.185 | 0.049 | 0.2 | 3 | 13 |
| 27 | B3 | S027 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.162 | 17.174 | 0.017 | 0.2 | 3 | 13 |
| 28 | B4 | S028 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.102 | 17.095 | 0.011 | 0.2 | 3 | 13 |
| 29 | B5 | S029 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.198 | 17.239 | 0.059 | 0.2 | 3 | 13 |
| 30 | B6 | S030 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.011 | 16.977 | 0.048 | 0.2 | 3 | 12 |
| 31 | B7 | S031 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.228 | 17.193 | 0.049 | 0.2 | 3 | 13 |
| 32 | B8 | S032 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.349 | 17.288 | 0.086 | 0.2 | 3 | 13 |
| 33 | B9 | S033 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.273 | 17.258 | 0.021 | 0.2 | 3 | 13 |
| 34 | B10 | S034 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.866 | 16.902 | 0.051 | 0.2 | 3 | 12 |
| 35 | B11 | S035 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.092 | 17.075 | 0.025 | 0.2 | 3 | 13 |
| 36 | B12 | S036 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.81 | 16.808 | 0.003 | 0.2 | 3 | 12 |
| 37 | B13 | S037 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.716 | 17.718 | 0.004 | 0.2 | 3 | 13 |
| 38 | B14 | S038 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.963 | 17.966 | 0.005 | 0.2 | 3 | 13 |
| 39 | B15 | S039 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 18.116 | 18.117 | 0.001 | 0.2 | 3 | 14 |
| 40 | B16 | S040 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.866 | 17.922 | 0.078 | 0.2 | 3 | 13 |
| 41 | B17 | S041 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.818 | 17.81 | 0.011 | 0.2 | 3 | 13 |
| 42 | B18 | S042 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.971 | 17.931 | 0.057 | 0.2 | 3 | 13 |
| 43 | B19 | S043 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.48 | 17.513 | 0.046 | 0.2 | 3 | 13 |
| 44 | B20 | S044 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 18.101 | 18.102 | 0.001 | 0.2 | 3 | 14 |
| 45 | B21 | S045 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.862 | 17.886 | 0.034 | 0.2 | 3 | 13 |
| 46 | B22 | S046 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 18.212 | 18.227 | 0.022 | 0.2 | 3 | 14 |
| 47 | B23 | S047 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.792 | 17.759 | 0.047 | 0.2 | 3 | 13 |
| 48 | B24 | S048 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.996 | 17.96 | 0.051 | 0.2 | 3 | 13 |
| 49 | C1 | S025 | PGK1 | UNKNOWN | FAM | NFQ-MGB | 20.832 | 20.841 | 0.013 | 0.2 | 3 | 16 |
| 50 | C2 | S026 | PGK1 | UNKNOWN | FAM | NFQ-MGB | 20.722 | 20.718 | 0.005 | 0.2 | 3 | 16 |

… (250 more rows in the original file)

**Sheet: R2\_tgt**

| Experiment Name | CTP014\_R1\_run2\_tgt |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Experiment Run End Time | 2025-10-30 16:42 |   |   |   |   |   |   |   |   |   |   |   |
| Block Type | 384-Well Block |   |   |   |   |   |   |   |   |   |   |   |
| Chemistry | TAQMAN |   |   |   |   |   |   |   |   |   |   |   |
| Quantification Cycle Method | Ct |   |   |   |   |   |   |   |   |   |   |   |
| Passive Reference | ROX |   |   |   |   |   |   |   |   |   |   |   |
| Reaction volume (µL) | 10 |   |   |   |   |   |   |   |   |   |   |   |
| cDNA per well | 2 µL of 1:5 RT |   |   |   |   |   |   |   |   |   |   |   |
| Operator | L. Moore |   |   |   |   |   |   |   |   |   |   |   |
| Well | Well Position | Sample Name | Target Name | Task | Reporter | Quencher | CT | Ct Mean | Ct SD | Ct Threshold | Baseline Start | Baseline End |
| 1 | A1 | S025 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 36.39 | 36.347 | 0.061 | 0.2 | 3 | 32 |
| 2 | A2 | S026 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 36.146 | 36.329 | 0.259 | 0.2 | 3 | 32 |
| 3 | A3 | S027 | IDO1 | UNKNOWN | FAM | NFQ-MGB | Undetermined |   |   | 0.2 | 3 | 31 |
| 4 | A4 | S028 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 22.689 | 22.633 | 0.08 | 0.2 | 3 | 18 |
| 5 | A5 | S029 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 23.118 | 23.119 | 0.002 | 0.2 | 3 | 19 |
| 6 | A6 | S030 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 22.668 | 22.608 | 0.084 | 0.2 | 3 | 18 |
| 7 | A7 | S031 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 36.65 | 36.525 | 0.177 | 0.2 | 3 | 32 |
| 8 | A8 | S032 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 36.217 | 36.248 | 0.045 | 0.2 | 3 | 32 |
| 9 | A9 | S033 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 36.397 | 36.115 | 0.399 | 0.2 | 3 | 32 |
| 10 | A10 | S034 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 22.583 | 22.541 | 0.059 | 0.2 | 3 | 18 |
| 11 | A11 | S035 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 22.994 | 22.955 | 0.055 | 0.2 | 3 | 18 |
| 12 | A12 | S036 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 22.342 | 22.373 | 0.045 | 0.2 | 3 | 18 |
| 13 | A13 | S037 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 35.713 | 35.972 | 0.366 | 0.2 | 3 | 31 |
| 14 | A14 | S038 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 36.767 | 36.801 | 0.048 | 0.2 | 3 | 32 |
| 15 | A15 | S039 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 37.096 | 37.071 | 0.035 | 0.2 | 3 | 33 |
| 16 | A16 | S040 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 21.9 | 21.933 | 0.047 | 0.2 | 3 | 17 |
| 17 | A17 | S041 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 22.012 | 22.038 | 0.036 | 0.2 | 3 | 18 |
| 18 | A18 | S042 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 22.134 | 22.193 | 0.083 | 0.2 | 3 | 18 |
| 19 | A19 | S043 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 36.856 | 37.081 | 0.318 | 0.2 | 3 | 33 |
| 20 | A20 | S044 | IDO1 | UNKNOWN | FAM | NFQ-MGB | Undetermined |   |   | 0.2 | 3 | 31 |
| 21 | A21 | S045 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 36.681 | 36.685 | 0.006 | 0.2 | 3 | 32 |
| 22 | A22 | S046 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 22.45 | 22.434 | 0.022 | 0.2 | 3 | 18 |
| 23 | A23 | S047 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 21.947 | 21.945 | 0.002 | 0.2 | 3 | 17 |
| 24 | A24 | S048 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 22.249 | 22.334 | 0.12 | 0.2 | 3 | 18 |
| 25 | B1 | S025 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 36.304 | 36.347 | 0.061 | 0.2 | 3 | 32 |
| 26 | B2 | S026 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 36.512 | 36.329 | 0.259 | 0.2 | 3 | 32 |
| 27 | B3 | S027 | IDO1 | UNKNOWN | FAM | NFQ-MGB | Undetermined |   |   | 0.2 | 3 | 31 |
| 28 | B4 | S028 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 22.576 | 22.633 | 0.08 | 0.2 | 3 | 18 |
| 29 | B5 | S029 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 23.121 | 23.119 | 0.002 | 0.2 | 3 | 19 |
| 30 | B6 | S030 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 22.549 | 22.608 | 0.084 | 0.2 | 3 | 18 |
| 31 | B7 | S031 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 36.4 | 36.525 | 0.177 | 0.2 | 3 | 32 |
| 32 | B8 | S032 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 36.28 | 36.248 | 0.045 | 0.2 | 3 | 32 |
| 33 | B9 | S033 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 35.833 | 36.115 | 0.399 | 0.2 | 3 | 32 |
| 34 | B10 | S034 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 22.5 | 22.541 | 0.059 | 0.2 | 3 | 18 |
| 35 | B11 | S035 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 22.916 | 22.955 | 0.055 | 0.2 | 3 | 18 |
| 36 | B12 | S036 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 22.405 | 22.373 | 0.045 | 0.2 | 3 | 18 |
| 37 | B13 | S037 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 36.231 | 35.972 | 0.366 | 0.2 | 3 | 31 |
| 38 | B14 | S038 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 36.835 | 36.801 | 0.048 | 0.2 | 3 | 32 |
| 39 | B15 | S039 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 37.046 | 37.071 | 0.035 | 0.2 | 3 | 33 |
| 40 | B16 | S040 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 21.966 | 21.933 | 0.047 | 0.2 | 3 | 17 |
| 41 | B17 | S041 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 22.063 | 22.038 | 0.036 | 0.2 | 3 | 18 |
| 42 | B18 | S042 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 22.252 | 22.193 | 0.083 | 0.2 | 3 | 18 |
| 43 | B19 | S043 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 37.306 | 37.081 | 0.318 | 0.2 | 3 | 33 |
| 44 | B20 | S044 | IDO1 | UNKNOWN | FAM | NFQ-MGB | Undetermined |   |   | 0.2 | 3 | 31 |
| 45 | B21 | S045 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 36.689 | 36.685 | 0.006 | 0.2 | 3 | 32 |
| 46 | B22 | S046 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 22.419 | 22.434 | 0.022 | 0.2 | 3 | 18 |
| 47 | B23 | S047 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 21.944 | 21.945 | 0.002 | 0.2 | 3 | 17 |
| 48 | B24 | S048 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 22.419 | 22.334 | 0.12 | 0.2 | 3 | 18 |
| 49 | C1 | S025 | VEGFA | UNKNOWN | FAM | NFQ-MGB | 25.672 | 25.721 | 0.069 | 0.2 | 3 | 21 |
| 50 | C2 | S026 | VEGFA | UNKNOWN | FAM | NFQ-MGB | 25.62 | 25.6 | 0.028 | 0.2 | 3 | 21 |

… (100 more rows in the original file)

**Sheet: R3\_ref**

| Experiment Name | CTP014\_R1\_run3\_ref |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Experiment Run End Time | 2025-11-12 16:43 |   |   |   |   |   |   |   |   |   |   |   |
| Block Type | 384-Well Block |   |   |   |   |   |   |   |   |   |   |   |
| Chemistry | TAQMAN |   |   |   |   |   |   |   |   |   |   |   |
| Quantification Cycle Method | Ct |   |   |   |   |   |   |   |   |   |   |   |
| Passive Reference | ROX |   |   |   |   |   |   |   |   |   |   |   |
| Reaction volume (µL) | 10 |   |   |   |   |   |   |   |   |   |   |   |
| cDNA per well | 2 µL of 1:5 RT |   |   |   |   |   |   |   |   |   |   |   |
| Operator | L. Moore |   |   |   |   |   |   |   |   |   |   |   |
| Well | Well Position | Sample Name | Target Name | Task | Reporter | Quencher | CT | Ct Mean | Ct SD | Ct Threshold | Baseline Start | Baseline End |
| 1 | A1 | S049 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.472 | 17.514 | 0.06 | 0.2 | 3 | 13 |
| 2 | A2 | S050 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.543 | 17.5 | 0.061 | 0.2 | 3 | 13 |
| 3 | A3 | S051 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.496 | 17.468 | 0.04 | 0.2 | 3 | 13 |
| 4 | A4 | S052 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.867 | 17.891 | 0.033 | 0.2 | 3 | 13 |
| 5 | A5 | S053 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.825 | 17.854 | 0.04 | 0.2 | 3 | 13 |
| 6 | A6 | S054 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 18.003 | 18.005 | 0.002 | 0.2 | 3 | 14 |
| 7 | A7 | S055 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.542 | 16.567 | 0.035 | 0.2 | 3 | 12 |
| 8 | A8 | S056 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.665 | 16.666 | 0.001 | 0.2 | 3 | 12 |
| 9 | A9 | S057 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.528 | 16.505 | 0.033 | 0.2 | 3 | 12 |
| 10 | A10 | S058 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.242 | 16.215 | 0.037 | 0.2 | 3 | 12 |
| 11 | A11 | S059 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.43 | 16.435 | 0.008 | 0.2 | 3 | 12 |
| 12 | A12 | S060 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.056 | 16.067 | 0.015 | 0.2 | 3 | 12 |
| 13 | A13 | S061 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.078 | 17.075 | 0.005 | 0.2 | 3 | 13 |
| 14 | A14 | S062 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.338 | 17.399 | 0.086 | 0.2 | 3 | 13 |
| 15 | A15 | S063 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.241 | 17.272 | 0.044 | 0.2 | 3 | 13 |
| 16 | A16 | S064 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.528 | 17.494 | 0.048 | 0.2 | 3 | 13 |
| 17 | A17 | S065 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.2 | 17.133 | 0.095 | 0.2 | 3 | 13 |
| 18 | A18 | S066 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.446 | 17.4 | 0.065 | 0.2 | 3 | 13 |
| 19 | A19 | S067 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.149 | 16.122 | 0.038 | 0.2 | 3 | 12 |
| 20 | A20 | S068 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.185 | 16.194 | 0.013 | 0.2 | 3 | 12 |
| 21 | A21 | S069 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 15.944 | 15.921 | 0.033 | 0.2 | 3 | 11 |
| 22 | A22 | S070 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.081 | 16.125 | 0.062 | 0.2 | 3 | 12 |
| 23 | A23 | S071 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 15.999 | 15.957 | 0.059 | 0.2 | 3 | 11 |
| 24 | A24 | S072 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.052 | 16.013 | 0.055 | 0.2 | 3 | 12 |
| 25 | B1 | S049 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.557 | 17.514 | 0.06 | 0.2 | 3 | 13 |
| 26 | B2 | S050 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.457 | 17.5 | 0.061 | 0.2 | 3 | 13 |
| 27 | B3 | S051 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.439 | 17.468 | 0.04 | 0.2 | 3 | 13 |
| 28 | B4 | S052 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.914 | 17.891 | 0.033 | 0.2 | 3 | 13 |
| 29 | B5 | S053 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.882 | 17.854 | 0.04 | 0.2 | 3 | 13 |
| 30 | B6 | S054 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 18.006 | 18.005 | 0.002 | 0.2 | 3 | 14 |
| 31 | B7 | S055 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.591 | 16.567 | 0.035 | 0.2 | 3 | 12 |
| 32 | B8 | S056 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.667 | 16.666 | 0.001 | 0.2 | 3 | 12 |
| 33 | B9 | S057 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.481 | 16.505 | 0.033 | 0.2 | 3 | 12 |
| 34 | B10 | S058 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.189 | 16.215 | 0.037 | 0.2 | 3 | 12 |
| 35 | B11 | S059 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.441 | 16.435 | 0.008 | 0.2 | 3 | 12 |
| 36 | B12 | S060 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.077 | 16.067 | 0.015 | 0.2 | 3 | 12 |
| 37 | B13 | S061 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.071 | 17.075 | 0.005 | 0.2 | 3 | 13 |
| 38 | B14 | S062 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.46 | 17.399 | 0.086 | 0.2 | 3 | 13 |
| 39 | B15 | S063 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.303 | 17.272 | 0.044 | 0.2 | 3 | 13 |
| 40 | B16 | S064 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.46 | 17.494 | 0.048 | 0.2 | 3 | 13 |
| 41 | B17 | S065 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.066 | 17.133 | 0.095 | 0.2 | 3 | 13 |
| 42 | B18 | S066 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.354 | 17.4 | 0.065 | 0.2 | 3 | 13 |
| 43 | B19 | S067 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.095 | 16.122 | 0.038 | 0.2 | 3 | 12 |
| 44 | B20 | S068 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.204 | 16.194 | 0.013 | 0.2 | 3 | 12 |
| 45 | B21 | S069 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 15.897 | 15.921 | 0.033 | 0.2 | 3 | 11 |
| 46 | B22 | S070 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.169 | 16.125 | 0.062 | 0.2 | 3 | 12 |
| 47 | B23 | S071 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 15.915 | 15.957 | 0.059 | 0.2 | 3 | 11 |
| 48 | B24 | S072 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 15.974 | 16.013 | 0.055 | 0.2 | 3 | 12 |
| 49 | C1 | S049 | PGK1 | UNKNOWN | FAM | NFQ-MGB | 20.974 | 21.017 | 0.061 | 0.2 | 3 | 17 |
| 50 | C2 | S050 | PGK1 | UNKNOWN | FAM | NFQ-MGB | 21.064 | 21.063 | 0.001 | 0.2 | 3 | 17 |

… (250 more rows in the original file)

**Sheet: R3\_tgt**

| Experiment Name | CTP014\_R1\_run3\_tgt |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Experiment Run End Time | 2025-11-13 16:43 |   |   |   |   |   |   |   |   |   |   |   |
| Block Type | 384-Well Block |   |   |   |   |   |   |   |   |   |   |   |
| Chemistry | TAQMAN |   |   |   |   |   |   |   |   |   |   |   |
| Quantification Cycle Method | Ct |   |   |   |   |   |   |   |   |   |   |   |
| Passive Reference | ROX |   |   |   |   |   |   |   |   |   |   |   |
| Reaction volume (µL) | 10 |   |   |   |   |   |   |   |   |   |   |   |
| cDNA per well | 2 µL of 1:5 RT |   |   |   |   |   |   |   |   |   |   |   |
| Operator | L. Moore |   |   |   |   |   |   |   |   |   |   |   |
| Well | Well Position | Sample Name | Target Name | Task | Reporter | Quencher | CT | Ct Mean | Ct SD | Ct Threshold | Baseline Start | Baseline End |
| 1 | A1 | S049 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 35.493 | 35.511 | 0.025 | 0.2 | 3 | 31 |
| 2 | A2 | S050 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 36.861 | 36.924 | 0.09 | 0.2 | 3 | 32 |
| 3 | A3 | S051 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 36.703 | 36.703 |   | 0.2 | 3 | 32 |
| 4 | A4 | S052 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 21.837 | 21.809 | 0.04 | 0.2 | 3 | 17 |
| 5 | A5 | S053 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 21.866 | 21.881 | 0.022 | 0.2 | 3 | 17 |
| 6 | A6 | S054 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 22.136 | 22.192 | 0.079 | 0.2 | 3 | 18 |
| 7 | A7 | S055 | IDO1 | UNKNOWN | FAM | NFQ-MGB | Undetermined |   |   | 0.2 | 3 | 31 |
| 8 | A8 | S056 | IDO1 | UNKNOWN | FAM | NFQ-MGB | Undetermined | 37.258 |   | 0.2 | 3 | 33 |
| 9 | A9 | S057 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 36.295 | 36.42 | 0.177 | 0.2 | 3 | 32 |
| 10 | A10 | S058 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 20.515 | 20.553 | 0.053 | 0.2 | 3 | 16 |
| 11 | A11 | S059 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 20.829 | 20.84 | 0.016 | 0.2 | 3 | 16 |
| 12 | A12 | S060 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 20.475 | 20.521 | 0.065 | 0.2 | 3 | 16 |
| 13 | A13 | S061 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 34.906 | 35.272 | 0.517 | 0.2 | 3 | 31 |
| 14 | A14 | S062 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 36.1 | 36.452 | 0.498 | 0.2 | 3 | 32 |
| 15 | A15 | S063 | IDO1 | UNKNOWN | FAM | NFQ-MGB | Undetermined | 37.273 |   | 0.2 | 3 | 33 |
| 16 | A16 | S064 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 22.642 | 22.624 | 0.025 | 0.2 | 3 | 18 |
| 17 | A17 | S065 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 22.232 | 22.284 | 0.074 | 0.2 | 3 | 18 |
| 18 | A18 | S066 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 22.466 | 22.44 | 0.037 | 0.2 | 3 | 18 |
| 19 | A19 | S067 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 36.547 | 36.761 | 0.303 | 0.2 | 3 | 32 |
| 20 | A20 | S068 | IDO1 | UNKNOWN | FAM | NFQ-MGB | Undetermined |   |   | 0.2 | 3 | 31 |
| 21 | A21 | S069 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 35.252 | 35.18 | 0.102 | 0.2 | 3 | 31 |
| 22 | A22 | S070 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 21.122 | 21.148 | 0.037 | 0.2 | 3 | 17 |
| 23 | A23 | S071 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 21.25 | 21.258 | 0.012 | 0.2 | 3 | 17 |
| 24 | A24 | S072 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 21.142 | 21.099 | 0.06 | 0.2 | 3 | 17 |
| 25 | B1 | S049 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 35.529 | 35.511 | 0.025 | 0.2 | 3 | 31 |
| 26 | B2 | S050 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 36.988 | 36.924 | 0.09 | 0.2 | 3 | 32 |
| 27 | B3 | S051 | IDO1 | UNKNOWN | FAM | NFQ-MGB | Undetermined | 36.703 |   | 0.2 | 3 | 32 |
| 28 | B4 | S052 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 21.78 | 21.809 | 0.04 | 0.2 | 3 | 17 |
| 29 | B5 | S053 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 21.897 | 21.881 | 0.022 | 0.2 | 3 | 17 |
| 30 | B6 | S054 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 22.248 | 22.192 | 0.079 | 0.2 | 3 | 18 |
| 31 | B7 | S055 | IDO1 | UNKNOWN | FAM | NFQ-MGB | Undetermined |   |   | 0.2 | 3 | 31 |
| 32 | B8 | S056 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 37.258 | 37.258 |   | 0.2 | 3 | 33 |
| 33 | B9 | S057 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 36.545 | 36.42 | 0.177 | 0.2 | 3 | 32 |
| 34 | B10 | S058 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 20.59 | 20.553 | 0.053 | 0.2 | 3 | 16 |
| 35 | B11 | S059 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 20.851 | 20.84 | 0.016 | 0.2 | 3 | 16 |
| 36 | B12 | S060 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 20.567 | 20.521 | 0.065 | 0.2 | 3 | 16 |
| 37 | B13 | S061 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 35.637 | 35.272 | 0.517 | 0.2 | 3 | 31 |
| 38 | B14 | S062 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 36.804 | 36.452 | 0.498 | 0.2 | 3 | 32 |
| 39 | B15 | S063 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 37.273 | 37.273 |   | 0.2 | 3 | 33 |
| 40 | B16 | S064 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 22.607 | 22.624 | 0.025 | 0.2 | 3 | 18 |
| 41 | B17 | S065 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 22.336 | 22.284 | 0.074 | 0.2 | 3 | 18 |
| 42 | B18 | S066 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 22.414 | 22.44 | 0.037 | 0.2 | 3 | 18 |
| 43 | B19 | S067 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 36.975 | 36.761 | 0.303 | 0.2 | 3 | 32 |
| 44 | B20 | S068 | IDO1 | UNKNOWN | FAM | NFQ-MGB | Undetermined |   |   | 0.2 | 3 | 31 |
| 45 | B21 | S069 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 35.108 | 35.18 | 0.102 | 0.2 | 3 | 31 |
| 46 | B22 | S070 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 21.174 | 21.148 | 0.037 | 0.2 | 3 | 17 |
| 47 | B23 | S071 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 21.267 | 21.258 | 0.012 | 0.2 | 3 | 17 |
| 48 | B24 | S072 | IDO1 | UNKNOWN | FAM | NFQ-MGB | 21.057 | 21.099 | 0.06 | 0.2 | 3 | 17 |
| 49 | C1 | S049 | VEGFA | UNKNOWN | FAM | NFQ-MGB | 25.098 | 25.123 | 0.036 | 0.2 | 3 | 21 |
| 50 | C2 | S050 | VEGFA | UNKNOWN | FAM | NFQ-MGB | 25.397 | 25.368 | 0.041 | 0.2 | 3 | 21 |

… (100 more rows in the original file)

**Sheet: R4\_ref**

| Experiment Name | CTP014\_R1\_run4\_ref |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Experiment Run End Time | 2025-11-26 16:44 |   |   |   |   |   |   |   |   |   |   |   |
| Block Type | 384-Well Block |   |   |   |   |   |   |   |   |   |   |   |
| Chemistry | TAQMAN |   |   |   |   |   |   |   |   |   |   |   |
| Quantification Cycle Method | Ct |   |   |   |   |   |   |   |   |   |   |   |
| Passive Reference | ROX |   |   |   |   |   |   |   |   |   |   |   |
| Reaction volume (µL) | 10 |   |   |   |   |   |   |   |   |   |   |   |
| cDNA per well | 2 µL of 1:5 RT |   |   |   |   |   |   |   |   |   |   |   |
| Operator | L. Moore |   |   |   |   |   |   |   |   |   |   |   |
| Well | Well Position | Sample Name | Target Name | Task | Reporter | Quencher | CT | Ct Mean | Ct SD | Ct Threshold | Baseline Start | Baseline End |
| 1 | A1 | S073 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.386 | 17.391 | 0.007 | 0.2 | 3 | 13 |
| 2 | A2 | S074 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.657 | 17.743 | 0.122 | 0.2 | 3 | 13 |
| 3 | A3 | S075 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.622 | 17.587 | 0.05 | 0.2 | 3 | 13 |
| 4 | A4 | S076 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.197 | 17.218 | 0.029 | 0.2 | 3 | 13 |
| 5 | A5 | S077 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.329 | 17.307 | 0.031 | 0.2 | 3 | 13 |
| 6 | A6 | S078 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 18.061 | 18.114 | 0.075 | 0.2 | 3 | 14 |
| 7 | A7 | S079 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.337 | 16.287 | 0.071 | 0.2 | 3 | 12 |
| 8 | A8 | S080 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.162 | 16.176 | 0.021 | 0.2 | 3 | 12 |
| 9 | A9 | S081 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.376 | 16.389 | 0.019 | 0.2 | 3 | 12 |
| 10 | A10 | S082 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.375 | 16.338 | 0.052 | 0.2 | 3 | 12 |
| 11 | A11 | S083 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.417 | 16.428 | 0.016 | 0.2 | 3 | 12 |
| 12 | A12 | S084 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.05 | 16.061 | 0.016 | 0.2 | 3 | 12 |
| 13 | A13 | S085 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.949 | 17.928 | 0.029 | 0.2 | 3 | 13 |
| 14 | A14 | S086 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.97 | 17.944 | 0.036 | 0.2 | 3 | 13 |
| 15 | A15 | S087 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.797 | 17.759 | 0.054 | 0.2 | 3 | 13 |
| 16 | A16 | S088 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.608 | 17.614 | 0.008 | 0.2 | 3 | 13 |
| 17 | A17 | S089 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.996 | 17.999 | 0.004 | 0.2 | 3 | 13 |
| 18 | A18 | S090 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.943 | 17.956 | 0.018 | 0.2 | 3 | 13 |
| 19 | A19 | S091 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.792 | 16.778 | 0.02 | 0.2 | 3 | 12 |
| 20 | A20 | S092 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.299 | 16.3 | 0.001 | 0.2 | 3 | 12 |
| 21 | A21 | S093 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.585 | 16.552 | 0.047 | 0.2 | 3 | 12 |
| 22 | A22 | S094 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.45 | 16.404 | 0.066 | 0.2 | 3 | 12 |
| 23 | A23 | S095 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.8 | 16.825 | 0.035 | 0.2 | 3 | 12 |
| 24 | A24 | S096 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.592 | 16.594 | 0.003 | 0.2 | 3 | 12 |
| 25 | B1 | S073 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.396 | 17.391 | 0.007 | 0.2 | 3 | 13 |
| 26 | B2 | S074 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.829 | 17.743 | 0.122 | 0.2 | 3 | 13 |
| 27 | B3 | S075 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.551 | 17.587 | 0.05 | 0.2 | 3 | 13 |
| 28 | B4 | S076 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.238 | 17.218 | 0.029 | 0.2 | 3 | 13 |
| 29 | B5 | S077 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.285 | 17.307 | 0.031 | 0.2 | 3 | 13 |
| 30 | B6 | S078 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 18.167 | 18.114 | 0.075 | 0.2 | 3 | 14 |
| 31 | B7 | S079 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.236 | 16.287 | 0.071 | 0.2 | 3 | 12 |
| 32 | B8 | S080 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.191 | 16.176 | 0.021 | 0.2 | 3 | 12 |
| 33 | B9 | S081 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.403 | 16.389 | 0.019 | 0.2 | 3 | 12 |
| 34 | B10 | S082 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.301 | 16.338 | 0.052 | 0.2 | 3 | 12 |
| 35 | B11 | S083 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.439 | 16.428 | 0.016 | 0.2 | 3 | 12 |
| 36 | B12 | S084 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.072 | 16.061 | 0.016 | 0.2 | 3 | 12 |
| 37 | B13 | S085 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.908 | 17.928 | 0.029 | 0.2 | 3 | 13 |
| 38 | B14 | S086 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.919 | 17.944 | 0.036 | 0.2 | 3 | 13 |
| 39 | B15 | S087 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.721 | 17.759 | 0.054 | 0.2 | 3 | 13 |
| 40 | B16 | S088 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.62 | 17.614 | 0.008 | 0.2 | 3 | 13 |
| 41 | B17 | S089 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 18.002 | 17.999 | 0.004 | 0.2 | 3 | 13 |
| 42 | B18 | S090 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 17.968 | 17.956 | 0.018 | 0.2 | 3 | 13 |
| 43 | B19 | S091 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.764 | 16.778 | 0.02 | 0.2 | 3 | 12 |
| 44 | B20 | S092 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.301 | 16.3 | 0.001 | 0.2 | 3 | 12 |
| 45 | B21 | S093 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.518 | 16.552 | 0.047 | 0.2 | 3 | 12 |
| 46 | B22 | S094 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.357 | 16.404 | 0.066 | 0.2 | 3 | 12 |
| 47 | B23 | S095 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.85 | 16.825 | 0.035 | 0.2 | 3 | 12 |
| 48 | B24 | S096 | GAPDH | UNKNOWN | FAM | NFQ-MGB | 16.596 | 16.594 | 0.003 | 0.2 | 3 | 12 |
| 49 | C1 | S073 | PGK1 | UNKNOWN | FAM | NFQ-MGB | 21.191 | 21.159 | 0.045 | 0.2 | 3 | 17 |
| 50 | C2 | S074 | PGK1 | UNKNOWN | FAM | NFQ-MGB | 21.481 | 21.495 | 0.019 | 0.2 | 3 | 17 |

… (250 more rows in the original file)

**Sheet: R4\_tgt**

| Experiment Name | CTP014\_R1\_run4\_tgt |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Experiment Run End Time | 2025-11-27 16:44 |   |   |   |   |   |   |   |   |   |   |   |
| Block Type | 384-Well Block |   |   |   |   |   |   |   |   |   |   |   |
| Chemistry | TAQMAN |   |   |   |   |   |   |   |   |   |   |   |
| Quantification Cycle Method | Ct |   |   |   |   |   |   |   |   |   |   |   |

… (the rest is in the original file)

## CTP-014\_R1\_quicklook.pdf

[Open the file](inputs/CTP-014_R1_quicklook.pdf) · PDF, 48 KB

```
--- page 1 of 2 ---
Control
Hypoxia
only
IFN-γ
only
Dual
0.0
0.2
0.4
0.6
0.8
1.0
1.2
Relative expression
p = 0.80
IDO1 mRNA (IFN-γ only = 1)
Control
Hypoxia
only
IFN-γ
only
Dual
0
50
100
150
200
250
nmol per 10⁶ cells
p = 0.02
Kynurenine at 72 h
CTP-014 Round 1 quick look: 2% O₂ adds nothing to IFN-γ
L. Moore, 12 Jan 2026. Analysis as protocol v1.2 section 8. Bars are mean ± SEM (geometric for qPCR), n = 24 wells per arm.
Dual vs IFN-γ only: IDO1 0.95-fold. Kynurenine per 10⁶ cells 0.90-fold. Unprimed IDO1 is at or past cycle 36.

--- page 2 of 2 ---
Dropped
Gene
M when dropped
1
B2M
1.19
2
ACTB
0.64
3
TBP
0.57
4
YWHAZ
0.69
Kept
GAPDH + PGK1
0.16
Control
Hypoxia
only
IFN-γ
only
Dual
0.00
0.25
0.50
0.75
1.00
1.25
1.50
1.75
VEGFA
Control
Hypoxia
only
IFN-γ
only
Dual
0.0
0.2
0.4
0.6
0.8
1.0
CD274
Normalization and secondary targets
geNorm, all 96 samples
IFN-γ only = 1
VEGFA is up 1.6-fold in dual, so the cells saw the low oxygen. CD274 does not improve.
Neither part of the section 9 rule is met. Proposal: drop low oxygen, release TG-2, take Round 2 to IFN-γ dose.
```

## CTP-014\_R2\_draft\_plan.docx

[Open the file](inputs/CTP-014_R2_draft_plan.docx) · Word document, 37 KB

N. Luna, 13 Jan 2026. Draft for Thursday.

#### Where we are

On Logan's quick look, 2% O2 adds nothing on top of IFN-γ. I suggest we stop carrying it and use Round 2 to see how low we can take the IFN-γ dose, since that is the expensive part of the GMP process.

#### Design

| **Item**      | **Plan**                                                                                                  |
|---------------|-----------------------------------------------------------------------------------------------------------|
| Question      | Can 10 or 25 ng/mL IFN-γ match 50 ng/mL?                                                                  |
| Oxygen        | 21% only. Release TG-2.                                                                                   |
| Lots          | BM-2204, BM-2306, BM-2311. All three attach well and give no trouble.                                     |
| Passage       | P4 at seeding                                                                                             |
| Plates        | One 6-well plate per lot per dose, all six wells primed. n = 18 wells per dose.                           |
| Schedule      | 10 ng/mL in slot A, 25 ng/mL in slot B, 50 ng/mL in slot C. One dose a week keeps the medium prep simple. |
| Harvest       | 72 h, as Round 1                                                                                          |
| Readouts      | Kynurenine per 10⁶ cells and full qPCR panel on every well                                                |
| Normalization | GAPDH and PGK1 (geNorm winners in Round 1)                                                                |
| Success       | No significant difference from 50 ng/mL by t-test                                                         |

#### Cost

Christopher has it at just over \$10,000, inside the \$12,000.

#### After that

Lock the dose on 16 March and write it into the engineering batch record.

## CTP-014\_R2\_resources.xlsx

[Open the file](inputs/CTP-014_R2_resources.xlsx) · Excel workbook, 7 KB

**Sheet: Slots and capacity**

| CTP-014 Round 2 – what we have to work with |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| C. Wheeler, updated 14 Jan 2026 |   |   |   |   |   |   |   |
| Slot | Thaw by | Seed (day −1) | t0 (prime + gas) | Plates out by | TG-2 space (6-well plates) | Plates one person can run (all incubators) | Kyn plates Carlos can read |
| A | 2026-01-23 | 2026-02-02 | 2026-02-03 | 2026-02-06 | 4 | 8 | 2 |
| B | 2026-02-06 | 2026-02-16 | 2026-02-17 | 2026-02-20 | 4 | 8 | 2 |
| C | 2026-02-20 | 2026-03-02 | 2026-03-03 | 2026-03-06 | 4 | 8 | 2 |
| TG-2 is the only tri-gas incubator we can use. The other half of the chamber belongs to the cartilage group for the whole quarter. No fourth slot before April. |   |   |   |   |   |   |   |
| A plate sits in one incubator for the whole run, so every well on it sees the same O2. |   |   |   |   |   |   |   |
| HC-5 (21% O2) has plenty of room. The limit there is Nicholas's hands. |   |   |   |   |   |   |   |
| TG-2 hold lapses at close of business Fri 23 Jan. If we are not using it, Logan's group takes it from the 26th. |   |   |   |   |   |   |   |
| Kyn and qPCR data come back five working days after plates are out. qPCR has no practical limit other than cost. |   |   |   |   |   |   |   |
| Go/no-go meeting for the engineering runs: Mon 16 Mar 2026, 1:00 pm. |   |   |   |   |   |   |   |

**Sheet: Costs**

| Item | Unit | US\$ | Note |
|---|---|---|---|
| Thaw and expansion | per lot per slot | 620 | hPL medium, flasks, in-process mycoplasma |
| 6-well plate, set up and fed | per plate | 85 | medium, heparin, IFN-γ at any dose up to 50 ng/mL |
| TG-2 booking and N2 | per slot used | 450 |   |
| Kynurenine assay | per well sampled | 9 | run in duplicate |
| Count and viability | per well counted | 4 | uses up the well |
| RNA + qPCR, up to 6 assays | per well sampled | 42 | in duplicate |
| RNA + qPCR, full 9-assay panel | per well sampled | 64 | in duplicate |
| Left in cost center 4410-CT for Round 2 |   | 12000 | Hard stop. Nothing more until the new fiscal year in July. |
| Draft plan (N. Luna, 13 Jan) as costed |   |   |   |
| Item | Quantity | US\$ | Note |
| Thaw and expansion | 9 | 5580 | 3 lots in each of 3 slots |
| Plates | 9 | 765 |   |
| TG-2 | 0 | 0 | not used |
| Kyn + count | 54 | 702 | every well |
| qPCR, full panel | 54 | 3456 | every well |
| Total |   | 10503 |   |

## MSC\_bank\_inventory\_2026-01-12.xlsx

[Open the file](inputs/MSC_bank_inventory_2026-01-12.xlsx) · Excel workbook, 7 KB

**Sheet: BM-MSC bank**

| BM-MSC research bank – LN2 tank 6, racks 2–4 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Counted 12 Jan 2026, J. Murray |   |   |   |   |   |   |   |   |   |   |
| Lot | Donor no. | Aspirate date | Sex / age | Banked at | Vials banked | Vials left | Viable cells/vial (×10⁶) | Mycoplasma | Sterility | Remarks |
| BM-2204 | D-1187 | 2022-03-08 | F / 31 | P2 | 14 | 4 | 1.1 | Neg | Pass | CTP-014 R1 |
| BM-2209 | D-1203 | 2022-05-17 | M / 44 | P2 | 10 | 2 | 0.9 | Neg | Pass | CTP-014 R1 |
| BM-2213 | D-1219 | 2022-07-12 | M / 26 | P2 | 16 | 6 | 1.2 | Neg | Pass | CTP-014 R1 |
| BM-2216 | D-1228 | 2022-08-02 | F / 52 | P2 | 11 | 11 | 0.7 | Neg | FAIL | Quarantine, rack 4. Awaiting discard paperwork |
| BM-2218 | D-1242 | 2022-09-13 | F / 38 | P2 | 13 | 5 | 1 | Neg | Pass | CTP-014 R1 |
| BM-2301 | D-1260 | 2023-01-24 | M / 35 | P2 | 12 | 4 | 1.2 | Neg | Pass | CTP-014 R1 |
| BM-2306 | D-1187 | 2023-03-21 | F / 32 | P2 | 15 | 7 | 1 | Neg | Pass | CTP-014 R1 |
| BM-2311 | D-1274 | 2023-06-06 | M / 29 | P2 | 12 | 5 | 1.1 | Neg | Pass | CTP-014 R1 |
| BM-2315 | D-1281 | 2023-08-29 | F / 47 | P2 | 9 | 2 | 0.9 | Neg | Pass | CTP-014 R1 |
| BM-2320 | D-1290 | 2023-11-14 | F / 24 | P2 | 12 | 9 | 1.2 | Neg | Pass |   |
| BM-2402 | D-1302 | 2024-02-06 | M / 41 | P2 | 12 | 8 | 1 | Neg | Pass |   |
| BM-2405 | D-1242 | 2024-03-19 | F / 40 | P2 | 12 | 8 | 1.1 | Neg | Pass |   |
| BM-2409 | D-1311 | 2024-06-25 | M / 33 | P3 | 18 | 15 | 1.4 | Neg | Pass | Slow P0, banked one passage late |
| BM-2412 | D-1317 | 2024-09-10 | M / 22 | P2 | 13 | 10 | 1.3 | Neg | Pass |   |
| BM-2416 | D-1325 | 2024-12-03 | F / 36 | P2 | 12 | 9 | 1.1 | Retest | Pass | First PCR indeterminate. Repeat due back Fri 13 Feb. Not for issue before then |
| BM-2503 | D-1338 | 2025-03-11 | F / 28 | P2 | 14 | 11 | 1.2 | Neg | Pass |   |
| Issue rules |   |   |   |   |   |   |   |   |   |   |
| 1. The last two vials of every lot are retains and are not issued. |   |   |   |   |   |   |   |   |   |   |
| 2. One vial covers one lot for one culture run. |   |   |   |   |   |   |   |   |   |   |
| 3. The standard 10-day thaw and expansion takes a lot up two passages (vial at P2 is seeded at P4). |   |   |   |   |   |   |   |   |   |   |
| 4. Nothing on quarantine or with an open mycoplasma result leaves the tank. |   |   |   |   |   |   |   |   |   |   |
| 5. Give me two working days for a pull. Tank room is closed Mon 19 Jan. |   |   |   |   |   |   |   |   |   |   |

## Round\_2\_asks.eml

[Open the file](inputs/Round_2_asks.eml) · email, 2 KB

```
From: Kathryn Stevens <kstevens@missionreachblood.org>
To: Monique Banks <mbanks@missionreachblood.org>
Cc: Nicholas Luna <nluna@missionreachblood.org>, <>
Date: Wed, 14 Jan 2026 18:22:41 -0600
Subject: Round 2 - everyone's asks, so they're in one place

Monique,

For tomorrow's agenda. This is what people have asked me for on Round 2.

Nicholas: IFN-gamma dose. 10, 25 and 50 ng/mL.

Carlos: a proper time course, 24, 48 and 72 h.

Albert: P4 against P6 in every donor, because manufacturing will end up
at P6. He also told me that anything under about 1.5x on IDO activity
isn't worth a tri-gas step to him, with the gas, the validation and the
extra failure modes. So if oxygen is still a live question after Round 1,
size Round 2 to pick up 1.5x. The usual 80% power and two-sided 5%.

Logan: full qPCR panel on every well, so we never have to go back.

Jin: would like us to stop running the same few lots into the ground.

Me: three wells per condition as before, and I need something I can
stand behind on 16 March. If oxygen is out, it's out, and I'd be glad of
the simpler process. If it's in, I need to be able to say why.

I know that's more than fits. Christopher's sheet has the slots and the
money, and neither will move. Somebody will have to choose.

Kathryn

Kathryn Stevens, PhD
Director, Cell Therapy Process Development
Mission Reach Blood & Tissue Center, San Antonio, TX

-----Original Message-----
From: Albert Kaplan
Sent: Wednesday, January 14, 2026 4:10 PM
To: Kathryn Stevens
Subject: RE: Round 2

P4 vs P6 in every donor, please. And on the oxygen: 1.5x or don't bother.
I'm in clinic Friday, reachable Tuesday.

Albert
```

## TG-2\_probe\_log\_2025-10-06\_to\_11-21.csv

[Open the file](inputs/TG-2_probe_log_2025-10-06_to_11-21.csv) · CSV table, 242 KB

| # Unit: TG-2 (tri-gas) independent probe SN 40417 cal due 2026-04 |   |   |   |   |
|---|---|---|---|---|
| # Interval 10 min |   |   |   |   |
| timestamp | O2\_pct | CO2\_pct | temp\_C | RH\_pct |
| 2025-10-06 00:00 | 20.65 | 4.97 | 37.1 | 94 |
| 2025-10-06 00:10 | 20.68 | 5.02 | 37.0 | 93 |
| 2025-10-06 00:20 | 20.76 | 4.97 | 37.1 | 93 |
| 2025-10-06 00:30 | 20.74 | 4.99 | 37.1 | 96 |
| 2025-10-06 00:40 | 20.60 | 5.00 | 37.1 | 93 |
| 2025-10-06 00:50 | 20.64 | 5.03 | 36.9 | 96 |
| 2025-10-06 01:00 | 20.71 | 4.93 | 37.0 | 93 |
| 2025-10-06 01:10 | 20.72 | 5.06 | 37.1 | 92 |
| 2025-10-06 01:20 | 20.66 | 4.94 | 37.0 | 93 |
| 2025-10-06 01:30 | 20.88 | 5.05 | 36.9 | 94 |
| 2025-10-06 01:40 | 20.58 | 4.99 | 36.9 | 91 |
| 2025-10-06 01:50 | 20.72 | 5.08 | 36.9 | 93 |
| 2025-10-06 02:00 | 20.63 | 4.98 | 37.0 | 92 |
| 2025-10-06 02:10 | 20.77 | 5.07 | 37.0 | 93 |
| 2025-10-06 02:20 | 20.83 | 5.05 | 37.1 | 93 |
| 2025-10-06 02:30 | 20.80 | 5.01 | 37.1 | 91 |
| 2025-10-06 02:40 | 20.73 | 5.07 | 37.0 | 92 |
| 2025-10-06 02:50 | 20.69 | 5.04 | 37.1 | 92 |
| 2025-10-06 03:00 | 20.67 | 5.04 | 37.0 | 93 |
| 2025-10-06 03:10 | 20.77 | 4.94 | 37.0 | 93 |
| 2025-10-06 03:20 | 20.65 | 5.06 | 37.0 | 93 |
| 2025-10-06 03:30 | 20.63 | 4.90 | 37.1 | 94 |
| 2025-10-06 03:40 | 20.65 | 5.02 | 37.0 | 94 |
| 2025-10-06 03:50 | 20.66 | 4.99 | 37.0 | 93 |
| 2025-10-06 04:00 | 20.86 | 5.03 | 37.0 | 94 |
| 2025-10-06 04:10 | 20.76 | 5.01 | 36.9 | 92 |
| 2025-10-06 04:20 | 20.66 | 4.95 | 37.0 | 95 |
| 2025-10-06 04:30 | 20.72 | 5.03 | 37.1 | 92 |
| 2025-10-06 04:40 | 20.72 | 5.07 | 37.1 | 93 |
| 2025-10-06 04:50 | 20.75 | 5.05 | 37.1 | 94 |
| 2025-10-06 05:00 | 20.60 | 4.90 | 37.0 | 91 |
| 2025-10-06 05:10 | 20.68 | 4.97 | 37.0 | 92 |
| 2025-10-06 05:20 | 20.85 | 4.85 | 37.1 | 93 |
| 2025-10-06 05:30 | 20.69 | 4.98 | 37.0 | 93 |
| 2025-10-06 05:40 | 20.71 | 5.02 | 37.0 | 92 |
| 2025-10-06 05:50 | 20.63 | 4.95 | 37.0 | 93 |
| 2025-10-06 06:00 | 20.69 | 4.88 | 37.0 | 94 |
| 2025-10-06 06:10 | 20.51 | 5.12 | 36.8 | 94 |
| 2025-10-06 06:20 | 20.75 | 4.92 | 37.0 | 93 |
| 2025-10-06 06:30 | 20.66 | 4.96 | 36.9 | 91 |
| 2025-10-06 06:40 | 20.50 | 5.05 | 37.0 | 93 |
| 2025-10-06 06:50 | 20.66 | 4.99 | 37.0 | 94 |
| 2025-10-06 07:00 | 20.54 | 4.98 | 37.0 | 93 |
| 2025-10-06 07:10 | 20.67 | 5.00 | 37.0 | 92 |
| 2025-10-06 07:20 | 20.65 | 4.91 | 37.0 | 93 |
| 2025-10-06 07:30 | 20.78 | 5.06 | 37.0 | 95 |
| 2025-10-06 07:40 | 20.71 | 4.95 | 36.8 | 94 |
| 2025-10-06 07:50 | 20.73 | 4.93 | 37.2 | 93 |
| 2025-10-06 08:00 | 20.73 | 4.94 | 37.1 | 93 |
| 2025-10-06 08:10 | 20.60 | 5.11 | 37.1 | 93 |
| 2025-10-06 08:20 | 20.74 | 5.00 | 37.0 | 93 |
| 2025-10-06 08:30 | 20.66 | 5.00 | 36.9 | 92 |
| 2025-10-06 08:40 | 20.67 | 5.02 | 37.0 | 95 |
| 2025-10-06 08:50 | 20.72 | 4.99 | 37.0 | 93 |
| 2025-10-06 09:00 | 20.71 | 5.04 | 37.0 | 94 |
| 2025-10-06 09:10 | 20.78 | 4.90 | 37.1 | 94 |
| 2025-10-06 09:20 | 20.69 | 4.91 | 37.0 | 93 |

… (6,711 more rows in the original file)
