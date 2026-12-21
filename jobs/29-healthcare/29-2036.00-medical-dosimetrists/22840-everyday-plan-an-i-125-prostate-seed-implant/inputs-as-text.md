# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BT-LDR-04\_preplanning\_procedure.docx

[Open the file](inputs/BT-LDR-04_preplanning_procedure.docx) · Word document, 38 KB

**Verdigris Urology Group, PLLC · Prostate Brachytherapy Center**

#### BT-LDR-04 I-125 Prostate Preplanning

Revision 7, effective 1 October 2025. Owner: Roger Howard, MS, DABR. Approved: Natalie Young, MD.

##### 1. Scope

Preplanned I-125 monotherapy implants with stranded seeds in preloaded needles. Boost and Pd-103 cases are covered in BT-LDR-05.

##### 2. Coordinates

- Template columns A, a, B, b … F, f, G are 5 mm apart. Column D is midline, x = 0. Patient right is negative x, so A = -3.0 cm and G = +3.0 cm.

- Template rows are in cm, in 0.5 steps; y equals the row number, increasing anteriorly.

- z = 0 is the base plane (most superior slice showing prostate). z increases toward the apex in 0.5 cm steps. Slice contours are taken as constant over ±0.25 cm.

- Retraction is the z of the tip seed center. A retraction of -0.5 places the tip seed 5 mm superior to the base plane.

##### 3. Loading rules

- Seed centers lie on slice planes, inside the PTV contour of that plane.

- Center-to-center spacing in a needle is 1.0 cm. A longer gap, in 0.5 cm steps, is allowed where a seed has to be left out. Never less than 1.0 cm.

- At least 2 seeds per needle. One seed strength per implant.

- No seed center within 5 mm of the urethral contour.

- Modified peripheral loading: most of the strength in the outer gland, with enough interior needles to keep the center above prescription without a urethral hot spot.

- Holes marked as blocked by the pubic arch are not used.

##### 4. Dose calculation

- TG-43U1, 1D formalism, point-by-point summation over all seeds, with the commissioned source dataset (LS-125S_TG43_source_data.xlsx). Homogeneous water, no interseed attenuation.

- Plan with the seed strength on the implant date. The vendor states lot strength at its own reference date, so decay from there, whole days.

- DVH grid no coarser than 2 × 2 × 2.5 mm over each whole structure.

- Vn is the percent of structure volume receiving at least n% of prescription. Dn is the minimum dose to the hottest n% of the volume. Dncc is the same for an absolute volume.

##### 5. Plan goals, 145 Gy monotherapy

| **Structure** | **Goal**                 | **Acceptable with planner comment** |
|---------------|--------------------------|-------------------------------------|
| PTV           | V100 ≥ 95%               | V100 90 to 95%                      |
| PTV           | D90 ≥ 145 Gy             | –                                   |
| PTV           | V150 ≤ 65%               | V150 65 to 70%                      |
| PTV           | V200 ≤ 30%               | V200 30 to 35%                      |
| Urethra       | D10 ≤ 150% (217.5 Gy)    | –                                   |
| Urethra       | D30 ≤ 140% (203 Gy)      | D30 140 to 150%                     |
| Rectum        | D2cc ≤ 100% (145 Gy)     | –                                   |
| Rectum        | D0.1cc ≤ 150% (217.5 Gy) | –                                   |

##### 6. Total strength check

Compare total implanted strength on the implant date with the center nomogram (145 Gy, our last 112 monotherapy cases). Interpolate linearly on TRUS prostate volume. Differences beyond ±10% need a comment.

| **Prostate volume (cm³)** | **20** | **25** | **30** | **35** | **40** | **45** | **50** |
|---------------------------|--------|--------|--------|--------|--------|--------|--------|
| Total strength (U)        | 28.5   | 33.0   | 37.2   | 41.2   | 45.0   | 48.7   | 52.3   |

##### 7. Plan printout (PDF)

- Template map with needle numbers and seeds per needle.

- One axial view per slice from the most superior to the most inferior PTV slice: contours, template grid, seeds in that plane, needles passing through it, and the 50, 100, 150 and 200% isodose lines, labelled in Gy or percent.

- DVH plot for PTV, prostate, urethra and rectum, and the parameter table from section 5.

- Case number on every page. Patient name does not appear.

##### 8. Seed order

- Order from the loading report once the plan is final. Group needles by loading pattern.

- Add 5 loose non-sterile seeds for the strength assay and 10 loose sterile seeds in a Mick cartridge as OR spares, all from the implant lot.

- The planner completes the form and leaves the signature and date to the physicist.

*Revision 7: rectum D0.1cc added; LS-125S replaces previous source model. Revision 6: assay seed count changed to 5.*

## LDR-2026-007\_TRUS\_volume\_study.pdf

[Open the file](inputs/LDR-2026-007_TRUS_volume_study.pdf) · PDF, 585 KB

```
--- page 1 of 5 ---
LDR-2026-007  TRUS volume study  10 Feb 2026
Page 1
Verdigris Urology Group, PLLC
TRUS Volume Study Report
Case
LDR-2026-007
MRN
VUG-0417286
Patient
R. T., 67 M
Study date
Tue 10 Feb 2026
Performed by
Sean Green, MD (urology)
Contours
Natalie Young, MD (prostate, PTV); K.
Maldonado, CMD (urethra, rectum)
Probe / stepper
Biplane 7.5 MHz, 5.0 mm steps,
template grid on
Setup
Dorsal lithotomy, 14 Fr Foley with aerated gel,
empty rectum
Volumes
Planimetry, area × 0.5 cm summed over all slices: prostate 36.0 cm³ (slices 3–11), PTV 52.0 cm³ (slices 2–12).
Maximum prostate width 4.7 cm, height 2.8 cm, length 4.5 cm. Right lobe slightly fuller than left.
Slice table
Slice
z (cm)
Prostate (cm²)
PTV (cm²)
Urethra center (x, y)
Rectal wall, anterior y at midline
1
-1.0
–
–
–
0.88
2
-0.5
–
7.44
0.03, 2.97
0.87
3
+0.0
7.30
9.55
0.03, 2.90
0.86
4
+0.5
8.98
11.47
0.04, 2.80
0.82
5
+1.0
10.21
12.87
0.04, 2.70
0.80
6
+1.5
10.73
13.45
0.04, 2.60
0.76
7
+2.0
10.12
12.77
0.05, 2.50
0.74
8
+2.5
8.98
11.49
0.04, 2.44
0.74
9
+3.0
7.29
9.57
0.03, 2.38
0.74
10
+3.5
5.23
7.18
0.01, 2.37
0.74
11
+4.0
3.19
4.74
0.00, 2.36
0.75
12
+4.5
–
3.52
-0.01, 2.39
0.83
13
+5.0
–
–
–
0.89
Findings
No median lobe, no TURP defect. Few scattered calcifications along the surgical capsule at mid-gland, not shadowing.
Seminal vesicles normal.
Pubic arch: checked at the same sitting by withdrawing the probe to the arch with the template grid on. Arch overlies
template columns A, a and B on the right and F, f and G on the left at row 4.0 and above. Everything medial to those
columns, and everything below row 4.0, is clear.
Template registration: column D on the midline sagittal plane through the urethra, row 1.0 about 1 mm behind the
posterior capsule at mid-gland. Views are from the perineum, so patient right is on the left of each image.

--- page 2 of 5 ---
LDR-2026-007  TRUS volume study  10 Feb 2026
Page 2
Red prostate · cyan PTV · yellow urethra · green rectum. White dots: template holes, 5 mm.

--- page 3 of 5 ---
LDR-2026-007  TRUS volume study  10 Feb 2026
Page 3
Red prostate · cyan PTV · yellow urethra · green rectum. White dots: template holes, 5 mm.

--- page 4 of 5 ---
LDR-2026-007  TRUS volume study  10 Feb 2026
Page 4
Red prostate · cyan PTV · yellow urethra · green rectum. White dots: template holes, 5 mm.

--- page 5 of 5 ---
LDR-2026-007  TRUS volume study  10 Feb 2026
Page 5
Red prostate · cyan PTV · yellow urethra · green rectum. White dots: template holes, 5 mm.
```

## LDR-2026-007\_contours.csv

[Open the file](inputs/LDR-2026-007_contours.csv) · CSV table, 43 KB

| # Contour export - TRUS step-section volume study |   |   |   |   |   |
|---|---|---|---|---|---|
| # Case | LDR-2026-007 |   |   |   |   |
| # Study date | 2026-02-10 |   |   |   |   |
| # Units | cm (template coordinates: x=0 at column D; + toward patient left; y = template row number; z=0 at base plane; + toward apex) |   |   |   |   |
| # Contours closed; last point joins first |   |   |   |   |   |
| structure | slice | z\_cm | point | x\_cm | y\_cm |
| PROSTATE | 3 | 0.00 | 1 | 1.94 | 2.39 |
| PROSTATE | 3 | 0.00 | 2 | 1.93 | 2.56 |
| PROSTATE | 3 | 0.00 | 3 | 1.86 | 2.73 |
| PROSTATE | 3 | 0.00 | 4 | 1.73 | 2.89 |
| PROSTATE | 3 | 0.00 | 5 | 1.58 | 3.04 |
| PROSTATE | 3 | 0.00 | 6 | 1.42 | 3.19 |
| PROSTATE | 3 | 0.00 | 7 | 1.22 | 3.31 |
| PROSTATE | 3 | 0.00 | 8 | 1.01 | 3.42 |
| PROSTATE | 3 | 0.00 | 9 | 0.75 | 3.47 |
| PROSTATE | 3 | 0.00 | 10 | 0.52 | 3.53 |
| PROSTATE | 3 | 0.00 | 11 | 0.27 | 3.55 |
| PROSTATE | 3 | 0.00 | 12 | 0.02 | 3.58 |
| PROSTATE | 3 | 0.00 | 13 | -0.24 | 3.56 |
| PROSTATE | 3 | 0.00 | 14 | -0.49 | 3.53 |
| PROSTATE | 3 | 0.00 | 15 | -0.75 | 3.48 |
| PROSTATE | 3 | 0.00 | 16 | -1.00 | 3.42 |
| PROSTATE | 3 | 0.00 | 17 | -1.24 | 3.32 |
| PROSTATE | 3 | 0.00 | 18 | -1.44 | 3.19 |
| PROSTATE | 3 | 0.00 | 19 | -1.62 | 3.05 |
| PROSTATE | 3 | 0.00 | 20 | -1.75 | 2.89 |
| PROSTATE | 3 | 0.00 | 21 | -1.84 | 2.72 |
| PROSTATE | 3 | 0.00 | 22 | -1.91 | 2.56 |
| PROSTATE | 3 | 0.00 | 23 | -1.95 | 2.39 |
| PROSTATE | 3 | 0.00 | 24 | -1.96 | 2.23 |
| PROSTATE | 3 | 0.00 | 25 | -1.93 | 2.07 |
| PROSTATE | 3 | 0.00 | 26 | -1.87 | 1.91 |
| PROSTATE | 3 | 0.00 | 27 | -1.78 | 1.75 |
| PROSTATE | 3 | 0.00 | 28 | -1.61 | 1.62 |
| PROSTATE | 3 | 0.00 | 29 | -1.41 | 1.49 |
| PROSTATE | 3 | 0.00 | 30 | -1.19 | 1.39 |
| PROSTATE | 3 | 0.00 | 31 | -0.91 | 1.32 |
| PROSTATE | 3 | 0.00 | 32 | -0.60 | 1.31 |
| PROSTATE | 3 | 0.00 | 33 | -0.29 | 1.32 |
| PROSTATE | 3 | 0.00 | 34 | 0.02 | 1.32 |
| PROSTATE | 3 | 0.00 | 35 | 0.32 | 1.31 |
| PROSTATE | 3 | 0.00 | 36 | 0.62 | 1.30 |
| PROSTATE | 3 | 0.00 | 37 | 0.92 | 1.32 |
| PROSTATE | 3 | 0.00 | 38 | 1.19 | 1.37 |
| PROSTATE | 3 | 0.00 | 39 | 1.42 | 1.48 |
| PROSTATE | 3 | 0.00 | 40 | 1.62 | 1.60 |
| PROSTATE | 3 | 0.00 | 41 | 1.78 | 1.74 |
| PROSTATE | 3 | 0.00 | 42 | 1.90 | 1.89 |
| PROSTATE | 3 | 0.00 | 43 | 1.94 | 2.06 |
| PROSTATE | 3 | 0.00 | 44 | 1.95 | 2.23 |
| PROSTATE | 4 | 0.50 | 1 | 2.05 | 2.44 |
| PROSTATE | 4 | 0.50 | 2 | 2.00 | 2.63 |
| PROSTATE | 4 | 0.50 | 3 | 1.94 | 2.81 |
| PROSTATE | 4 | 0.50 | 4 | 1.85 | 3.00 |
| PROSTATE | 4 | 0.50 | 5 | 1.72 | 3.18 |
| PROSTATE | 4 | 0.50 | 6 | 1.55 | 3.34 |
| PROSTATE | 4 | 0.50 | 7 | 1.33 | 3.48 |
| PROSTATE | 4 | 0.50 | 8 | 1.10 | 3.61 |
| PROSTATE | 4 | 0.50 | 9 | 0.84 | 3.68 |
| PROSTATE | 4 | 0.50 | 10 | 0.57 | 3.74 |

… (1,494 more rows in the original file)

## LDR-2026-007\_planning\_directive.pdf

[Open the file](inputs/LDR-2026-007_planning_directive.pdf) · PDF, 4 KB

```
Form BT-F11 rev. 6   LDR-2026-007
Page 1
Verdigris Urology Group, PLLC
Prostate Brachytherapy Center, 6310 S. Lewis Ave., Suite 120, Tulsa, OK 74136
LDR Prostate Pre-Implant Directive and Planning Request
Case
LDR-2026-007
MRN
VUG-0417286
Patient
R. T., 67 M
Referring urologist
Sean Green, MD
Authorized user
Natalie Young, MD
Physicist
Roger Howard, MS, DABR
Implant date
Thu 5 Mar 2026, OR 2, 07:30
Directive date
Mon 16 Feb 2026
Diagnosis
Adenocarcinoma of the prostate, cT1c N0 M0. Grade Group 2 (3+4) in 3 of 12 cores, all right side: right mid lateral, right
mid medial, right apex lateral. PSA 6.8 ng/mL. Favorable intermediate risk. IPSS 8, peak flow 17 mL/s. No prior TURP,
no prior pelvic radiation, no ADT.
Prescription
Intent
[X] Monotherapy   [  ] Boost after EBRT
Radionuclide / source
I-125, Larkmoor LS-125S stranded seed, preloaded in 18 G needles
Prescribed dose
145 Gy minimum peripheral dose to the PTV, total decay, TG-43U1
Seed strength
0.45 to 0.55 U per seed on the implant date, single strength throughout
Treatment site
Prostate with PTV as contoured: 3 mm anterior and lateral, 0 mm posterior, 5 mm superior and
inferior
Technique
Preplanned, transperineal, TRUS guided, modified peripheral loading
Planning notes from the authorized user
1. Goals are those in procedure BT-LDR-04, section 5. If something has to give, let it be PTV coverage at the very base
or apex, not the urethra.
2. All positive cores are on the right. The right posterolateral prostate on slices 5 to 8 (z = +1.0 to +2.5), column b
outward and row 2.5 down, must sit entirely inside the 145 Gy line.
3. I would rather not go past 24 needles.
4. Respect the pubic arch limits in the volume study report.
Source order
Vendor: Larkmoor Isotopes, Norcross, GA. Purchase order VUG-PO-26-0318. Deliver Tue 3 Mar 2026 to the attention
of Minh Duncan, Radiation Safety Officer, at the address above. Radioactive materials license OK-31877-01.
Authorized user signature
Natalie Young, MD (electronically signed 16 Feb 2026 16:42)
Post-implant section of the directive (seeds implanted, total strength, dose delivered) is completed separately in the OR.
```

## LDR-2026-007\_preplan.xlsx

[Open the file](inputs/LDR-2026-007_preplan.xlsx) · Excel workbook, 11 KB

**Sheet: Plan summary**

| LDR Prostate Preplan: Plan Summary |   |   |   |
|---|---|---|---|
| Form BT-F12 rev. 4. Shaded cells are completed by the planner. |   |   |   |
| Case |   | Plan |   |
| Case no. | LDR-2026-007 | Planner |   |
| MRN | VUG-0417286 | Plan date |   |
| Implant date | 2026-03-05 | Number of needles |   |
| Authorized user | Natalie Young, MD | Number of seeds |   |
| Source | I-125, LS-125S | Strength per seed on implant date (U) |   |
| Prescribed dose (Gy) | 145 | Strength per seed on vendor reference date (U) |   |
| Prostate volume (cm³) |   | Total strength implanted, implant date (U) |   |
| PTV volume (cm³) |   | Nomogram total strength (U) and % difference |   |
| Dose-volume parameter | Goal | Planned value | Met? (Y/N) |
| PTV V100 (%) | ≥ 95 |   |   |
| PTV D90 (Gy) | ≥ 145 |   |   |
| PTV V150 (%) | ≤ 65 |   |   |
| PTV V200 (%) | ≤ 30 |   |   |
| Prostate V100 (%) | report |   |   |
| Prostate D90 (Gy) | report |   |   |
| Urethra D10 (Gy) | ≤ 217.5 (150%) |   |   |
| Urethra D30 (Gy) | ≤ 203 (140%) |   |   |
| Rectum D2cc (Gy) | ≤ 145 (100%) |   |   |
| Rectum D0.1cc (Gy) | ≤ 217.5 (150%) |   |   |
| Planner comments |   |   |   |
| Physics review (R. Howard) | Signature: | Date: |   |
| Authorized user approval (N. Young, MD) | Signature: | Date: |   |

**Sheet: Needle loading**

| Needle Loading Report |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| LDR-2026-007. Number needles top row to bottom row, and patient right to left within a row. |   |   |   |   |   |   |   |   |
| Needle no. | Template column | Template row | Retraction (cm) = z of tip seed | Seeds in needle | Seed spacing, center to center (cm) | Seed z positions (cm), tip first | Strength per seed, implant date (U) | Needle total (U) |
| Totals |   |   |   |   |   |   |   |   |

**Sheet: Template map**

| Template Map (viewed from the perineum) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LDR-2026-007. Enter needle number / seeds / retraction in each used hole, e.g. 4 / 5 / 0.0 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Row | A | a | B | b | C | c | D | d | E | e | F | f | G |
| 5 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4.5 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3.5 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2.5 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1.5 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Patient right |   |   |   |   |   |   |   |   |   |   |   |   | Patient left |

**Sheet: Seed coordinates**

| Seed Coordinates |   |   |   |   |   |
|---|---|---|---|---|---|
| LDR-2026-007. Template coordinates in cm: x = 0 at column D, + toward patient left; y = template row; z = 0 at base, + toward apex. |   |   |   |   |   |
| Seed no. | Needle no. | Template hole | x (cm) | y (cm) | z (cm) |

**Sheet: DVH**

| Cumulative DVH |   |   |   |   |   |
|---|---|---|---|---|---|
| LDR-2026-007. Percent of structure volume receiving at least the dose shown. |   |   |   |   |   |
| Dose (% of Rx) | Dose (Gy) | PTV (%) | Prostate (%) | Urethra (%) | Rectum (%) |
| 10 | 14.5 |   |   |   |   |
| 20 | 29 |   |   |   |   |
| 30 | 43.5 |   |   |   |   |
| 40 | 58 |   |   |   |   |
| 50 | 72.5 |   |   |   |   |
| 60 | 87 |   |   |   |   |
| 70 | 101.5 |   |   |   |   |
| 80 | 116 |   |   |   |   |
| 90 | 130.5 |   |   |   |   |
| 100 | 145 |   |   |   |   |
| 110 | 159.5 |   |   |   |   |
| 120 | 174 |   |   |   |   |
| 130 | 188.5 |   |   |   |   |
| 140 | 203 |   |   |   |   |
| 150 | 217.5 |   |   |   |   |
| 160 | 232 |   |   |   |   |
| 170 | 246.5 |   |   |   |   |
| 180 | 261 |   |   |   |   |
| 190 | 275.5 |   |   |   |   |
| 200 | 290 |   |   |   |   |
| 210 | 304.5 |   |   |   |   |
| 220 | 319 |   |   |   |   |
| 230 | 333.5 |   |   |   |   |
| 240 | 348 |   |   |   |   |
| 250 | 362.5 |   |   |   |   |
| 260 | 377 |   |   |   |   |
| 270 | 391.5 |   |   |   |   |
| 280 | 406 |   |   |   |   |
| 290 | 420.5 |   |   |   |   |
| 300 | 435 |   |   |   |   |

## LS-125S\_TG43\_source\_data.xlsx

[Open the file](inputs/LS-125S_TG43_source_data.xlsx) · Excel workbook, 8 KB

**Sheet: Source data**

| Larkmoor LS-125S: TG-43U1 dosimetry parameters, clinical dataset |   |   |
|---|---|---|
| Commissioned 14 Aug 2023, R. Howard. Annual QA 11 Aug 2025, no change. |   |   |
| Radionuclide | I-125 |   |
| Half-life (days) | 59.4 | Used for all decay and total-dose calculations |
| Construction | Silver rod in 0.05 mm Ti capsule, 4.5 x 0.8 mm | 6711-type design |
| Data source | TG-43U1 consensus values for the 6711-type design | Adopted after NIST-traceable comparison at commissioning |
| Active length L (cm) | 0.3 | Line-source geometry function |
| Dose rate constant (cGy/h per U) | 0.965 | Liquid water |
| Reference distance r0 (cm) | 1 |   |
| Conversion | 1.27 | U per mCi apparent activity |
| Formalism in clinical use: 1D, TG-43U1 eq. 10 |   |   |
| dose rate(r) = Sk × Λ × \[GL(r, 90°) / GL(r0, 90°)\] × gL(r) × φan(r) |   |   |
| GL(r, 90°) = 2 × arctan(L / 2r) / (L × r) |   |   |
| Total dose to full decay = initial dose rate × 24 × T½ / ln 2 |   |   |
| Linear interpolation between tabulated radii. Below 0.10 cm use the 0.10 cm dose; below 0.5 cm hold φan at 0.973; beyond 5 cm hold φan at 0.944. |   |   |

**Sheet: gL and phi\_an**

| Radial dose function (line source, L = 0.3 cm) and 1D anisotropy function |   |   |   |
|---|---|---|---|
| r (cm) | gL(r) | r (cm) | φan(r) |
| 0.1 | 1.055 | 0.5 | 0.973 |
| 0.15 | 1.078 | 1 | 0.944 |
| 0.25 | 1.082 | 2 | 0.941 |
| 0.5 | 1.071 | 3 | 0.942 |
| 0.75 | 1.042 | 4 | 0.943 |
| 1 | 1 | 5 | 0.944 |
| 1.5 | 0.908 |   |   |
| 2 | 0.814 |   |   |
| 3 | 0.632 |   |   |
| 4 | 0.496 |   |   |
| 5 | 0.364 |   |   |
| 6 | 0.27 |   |   |
| 7 | 0.199 |   |   |
| 8 | 0.148 |   |   |
| 9 | 0.109 |   |   |
| 10 | 0.0803 |   |   |

**Sheet: Check points**

| Planning calculation check points |   |   |
|---|---|---|
| Single 1.000 U seed in water, 1D formalism. Any planning calculation should agree within 1%. |   |   |
| r (cm) | Initial dose rate (cGy/h) | Total dose to full decay (Gy) |
| 0.5 | 3.937 | 80.973 |
| 1 | 0.911 | 18.736 |
| 1.5 | 0.3686 | 7.58 |
| 2 | 0.1858 | 3.822 |
| 3 | 0.0643 | 1.322 |
| 4 | 0.0284 | 0.584 |
| 5 | 0.0134 | 0.275 |

## Larkmoor\_order\_form.xlsx

[Open the file](inputs/Larkmoor_order_form.xlsx) · Excel workbook, 7 KB

**Sheet: Order form**

| Larkmoor Isotopes: I-125 Stranded Seed Order |   |   |   |
|---|---|---|---|
| LS-125S preloaded needles. Form LI-ORD-12. orders@larkmoorisotopes.com |   |   |   |
| Customer |   | Order |   |
| Account | VUG-2207  Verdigris Urology Group | Purchase order no. |   |
| Ship to |   | Case no. |   |
| Attention |   | Implant date |   |
| RAM license no. |   | Delivery date |   |
| Ordered by |   | Order date |   |
| Strength per seed at reference date (U) |   | Reference date and time | Mon 2 Mar 2026, 12:00 |
| Equivalent mCi per seed at reference date |   | Lot no. (see Lot availability) |   |
| Section A. Preloaded needles (one line per loading pattern) |   |   |   |
| Seeds per needle | Center-to-center spacing (cm); describe if uneven | Number of needles | Seeds on line |
| Section A totals |   |   |   |
| Section B. Loose seeds (same lot and strength) |   |   |   |
| Item | Sterile? | Number of seeds | Note |
| Loose seeds for customer assay | No |   |   |
| Loose seeds in Mick cartridge | Yes |   |   |
| Total seeds ordered (A + B) |   | Total strength at reference date (U) |   |
| Authorized signature |   | Date |   |
| Orders for delivery Tue 3 Mar 2026 close Fri 20 Feb 2026, 12:00. Needles are loaded tip first at the spacing stated; retraction is set by the customer in the OR. |   |   |   |

**Sheet: Lot availability**

| LS-125S lots for delivery week of 2 Mar 2026 |   |   |   |   |
|---|---|---|---|---|
| Strength is the lot nominal at the reference date, Mon 2 Mar 2026, 12:00. Seeds within a lot are within ±3% of nominal. |   |   |   |   |
| Lot no. | Strength (U per seed) | Seeds available | Stranded needles | Loose |
| LS26-411 | 0.4 | 220 | Yes | Yes |
| LS26-414 | 0.42 | 310 | Yes | Yes |
| LS26-417 | 0.44 | 280 | Yes | Yes |
| LS26-420 | 0.46 | 350 | Yes | Yes |
| LS26-423 | 0.48 | 400 | Yes | Yes |
| LS26-426 | 0.5 | 420 | Yes | Yes |
| LS26-429 | 0.52 | 360 | Yes | Yes |
| LS26-432 | 0.54 | 300 | Yes | Yes |
| LS26-435 | 0.56 | 240 | Yes | Yes |
| LS26-438 | 0.58 | 150 | Yes | Yes |
| LS26-441 | 0.6 | 160 | Yes | Yes |
