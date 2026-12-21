# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CC-80\_RevB\_fiber\_request\_2024-02-06.pdf

[Open the file](inputs/CC-80_RevB_fiber_request_2024-02-06.pdf) · PDF, 109 KB

```
--- page 1 of 2 ---
Farmington Valley Fiber Works
Custom Single-Mode Fiber Request
Form FVF-F-014, rev 5. Conventions, tolerances and test options are in capability sheet FVF-CAP-26. Send the 
completed form to orders@farmingtonvalleyfiber.com. FVF quotes and draws from this form alone, so every line 
needs an entry.
1  Customer and fiber
1a
Customer
Crow Creek Borehole Seismic LLC, Cheyenne, WY
1b
Engineering contact (name, email)
Randy Schmidt, rschmidt@crowcreekseismic.com
1c
Customer fiber name and revision
CC-80 Rev B
1d
Replaces (name, revision)
CC-80 Rev A
1e
Application and smallest service bend
Wound sensing coil, standard borehole sonde. 20 mm 
barrel.
2  Core and index profile
2a
Profile type
Step index, matched clad
2b
Core material / cladding material
GeO2-doped silica / undoped silica
2c
Core Δn, nominal and tolerance
0.0085 ± 0.0005
2d
Core diameter in fiber, nominal and tolerance 
(µm)
6.90 ± 0.12
2e
NA, nominal (calculated)
0.157
2f
Core V number at operating wavelength, 
nominal
2.19
3  Optical windows
3a
Operating wavelength (nm)
1550.12
3b
MFD at 1550 nm, Petermann II: nominal, min, 
max (µm)
7.95 nominal, 7.75 min, 8.17 max
3c
Fiber cutoff, 2 m: nominal, min, max (nm)
1365 nominal, 1298 min, 1431 max
3d
Attenuation at 1550 nm, max (dB/km)
0.8
4  Bend acceptance test (one per lot)
4a
Mandrel OD (mm) and number of turns
16 mm, 100 turns
4b
Max added loss at 1550 nm (dB)
0.30
5  Glass and coating
5a
Cladding diameter (µm)
80 ± 1
5b
Cladding non-circularity, max (%)
1.0
5c
Core/clad concentricity error, max (µm)
0.5
5d
Coating type and OD (µm)
High-temperature dual acrylate (150 °C), 165 ± 5
5e
Proof test (kpsi)
200
6  Preform
6a
Finished preform OD (mm)
20.0
6b
Core diameter in finished preform (mm)
1.725
6c
Core/clad diameter ratio
0.08625
FVF-F-014 rev 5

--- page 2 of 2 ---
7  Order
7a
Total length and minimum piece length
5 km total, 1 km minimum piece
7b
Needed by
2024-04-30
7c
Released by / date
R. Schmidt / 2024-02-06
8  Target index profile
Plot of Δn against radius, 0 to 40 µm, with the nominal core edge marked.
FVF-F-014 rev 5
```

## CC-80\_fiber\_test\_data.xlsx

[Open the file](inputs/CC-80_fiber_test_data.xlsx) · Excel workbook, 12 KB

**Sheet: Fiber lots**

| 80 um fiber lots from Farmington Valley Fiber Works |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Core dia and delta-n are FVF equivalent-step-index values from refracted near field on the drawn fiber, at 1550 nm, relative to undoped silica (n = 1.4440). |   |   |   |   |   |   |   |   |   |   |   |   |
| Cutoff is fiber cutoff on 2 m (TIA-455-80). MFD is Petermann II at 1550 nm. Attenuation by cutback at 1550 nm. |   |   |   |   |   |   |   |   |   |   |   |   |
| Lead fiber on all sondes is G.657.A1 125 um, MFD 9.8 um at 1550 nm (reel average). |   |   |   |   |   |   |   |   |   |   |   |   |
| Fiber | FVF lot | Received | Length (m) | Delta-n (ESI) | Core dia ESI (um) | NA | Clad dia (um) | Coating OD (um) | MFD 1550 (um) | Fiber cutoff, 2 m (nm) | Atten 1550 (dB/km) | Notes |
| CC-80-A | FV21-118-02 | 2021-06-14 | 4180 | 0.0072 | 7.52 | 0.1439 | 80.1 | 165 | 8.69 | 1366 | 0.47 | Rev A. 25 mm hydrophone coils. Superseded. |
| CC-80-B | FV24-031-01 | 2024-04-22 | 5260 | 0.0084 | 6.97 | 0.1558 | 79.9 | 166 | 7.99 | 1367 | 0.54 | Rev B first draw |
| CC-80-B | FV25-077-01 | 2025-09-09 | 5010 | 0.0086 | 6.88 | 0.1579 | 80.2 | 165 | 7.92 | 1369 | 0.55 | Rev B, in stock, 1.9 km left |
| HN-80-13 | FV-SAMPLE-3306 | 2026-05-19 | 500 | 0.0134 | 5.78 | 0.1972 | 80 | 165 | 6.43 | 1435 | 0.75 | FVF catalog fiber, sample reel |
| HN-80-16 | FV-SAMPLE-3307 | 2026-05-19 | 500 | 0.0161 | 5.22 | 0.2162 | 80.1 | 164 | 5.82 | 1427 | 0.89 | FVF catalog fiber, sample reel |

**Sheet: Bend tests**

| Mandrel bend loss, coated fiber, one layer, light tension (10 g), room temperature |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Source: DFB 1550.12 nm, polarization scrambled. Added loss = loss with turns on minus loss straight. Floor of the setup is 0.02 dB. |   |   |   |   |   |   |   |
| Date | Fiber | FVF lot | Mandrel OD (mm) | Turns | Added loss (dB) | By | Remark |
| 2021-07-08 | CC-80-A | FV21-118-02 | 25 | 500 | &lt;0.02 | RS | wound in 3 layers with slip paper, barrel too short |
| 2021-07-08 | CC-80-A | FV21-118-02 | 20 | 500 | 0.19 | RS |   |
| 2021-07-08 | CC-80-A | FV21-118-02 | 16 | 100 | 0.83 | RS |   |
| 2021-07-08 | CC-80-A | FV21-118-02 | 14 | 50 | 1.99 | RS |   |
| 2021-07-08 | CC-80-A | FV21-118-02 | 12 | 20 | 3.68 | RS |   |
| 2024-05-02 | CC-80-B | FV24-031-01 | 16 | 500 | 0.13 | AR |   |
| 2024-05-02 | CC-80-B | FV24-031-01 | 14 | 200 | 0.34 | AR |   |
| 2024-05-02 | CC-80-B | FV24-031-01 | 12 | 100 | 1.28 | AR |   |
| 2024-05-02 | CC-80-B | FV24-031-01 | 10 | 20 | 1.88 | AR |   |
| 2026-06-03 | CC-80-B | FV25-077-01 | 16 | 500 | 0.06 | AR |   |
| 2026-06-03 | CC-80-B | FV25-077-01 | 14 | 300 | 0.28 | AR |   |
| 2026-06-03 | CC-80-B | FV25-077-01 | 12 | 100 | 0.79 | AR |   |
| 2026-06-03 | CC-80-B | FV25-077-01 | 10 | 20 | 1.23 | AR |   |
| 2026-06-03 | CC-80-B | FV25-077-01 | 8 | 2 | 0.97 | AR | fiber recut after test |
| 2026-06-04 | HN-80-13 | FV-SAMPLE-3306 | 12 | 100 | &lt;0.02 | AR |   |
| 2026-06-04 | HN-80-13 | FV-SAMPLE-3306 | 10 | 100 | &lt;0.02 | AR |   |
| 2026-06-04 | HN-80-13 | FV-SAMPLE-3306 | 8 | 100 | &lt;0.02 | AR |   |
| 2026-06-04 | HN-80-16 | FV-SAMPLE-3307 | 10 | 100 | &lt;0.02 | AR |   |
| 2026-06-04 | HN-80-16 | FV-SAMPLE-3307 | 8 | 100 | &lt;0.02 | AR |   |

**Sheet: Splice log**

| Splice qualification, 80 um coil fiber to G.657.A1 lead, fusion program 14 (offset-clad, 4 s taper arc) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Loss is bidirectional average at 1550 nm. Redone joints stay in the log; a REDO joint is cut out and never ships. |   |   |   |   |   |   |
| Program 14 is the production recipe and is frozen for the slim sonde. |   |   |   |   |   |   |
| Splice no. | Date | Coil fiber | FVF lot | Loss (dB) | Status | Remark |
| 611 | 2026-06-08 | CC-80-A | FV21-118-02 | 0.031 | OK |   |
| 612 | 2026-06-08 | CC-80-A | FV21-118-02 | 0.032 | OK |   |
| 613 | 2026-06-08 | CC-80-A | FV21-118-02 | 0.023 | OK |   |
| 614 | 2026-06-08 | CC-80-A | FV21-118-02 | 0.023 | OK |   |
| 615 | 2026-06-08 | CC-80-A | FV21-118-02 | 0.038 | OK |   |
| 616 | 2026-06-08 | CC-80-A | FV21-118-02 | 0.033 | OK |   |
| 617 | 2026-06-08 | CC-80-A | FV21-118-02 | 0.038 | OK |   |
| 618 | 2026-06-08 | CC-80-A | FV21-118-02 | 0.012 | OK |   |
| 619 | 2026-06-08 | CC-80-A | FV21-118-02 | 0.025 | OK |   |
| 620 | 2026-06-08 | CC-80-A | FV21-118-02 | 0.02 | OK |   |
| 621 | 2026-06-08 | CC-80-B | FV24-031-01 | 0.049 | OK |   |
| 622 | 2026-06-08 | CC-80-B | FV24-031-01 | 0.06 | OK |   |
| 623 | 2026-06-08 | CC-80-B | FV24-031-01 | 0.042 | OK |   |
| 624 | 2026-06-08 | CC-80-B | FV24-031-01 | 0.072 | OK |   |
| 625 | 2026-06-08 | CC-80-B | FV24-031-01 | 0.032 | OK |   |
| 626 | 2026-06-08 | CC-80-B | FV24-031-01 | 0.068 | OK |   |
| 627 | 2026-06-08 | CC-80-B | FV24-031-01 | 0.214 | REDO | bad cleave, 80 um side, 1.8 deg |
| 628 | 2026-06-08 | CC-80-B | FV24-031-01 | 0.051 | OK | redo of 627 |
| 629 | 2026-06-08 | CC-80-B | FV24-031-01 | 0.049 | OK |   |
| 630 | 2026-06-08 | CC-80-B | FV24-031-01 | 0.055 | OK |   |
| 631 | 2026-06-08 | CC-80-B | FV24-031-01 | 0.053 | OK |   |
| 632 | 2026-06-09 | CC-80-B | FV25-077-01 | 0.082 | OK |   |
| 633 | 2026-06-09 | CC-80-B | FV25-077-01 | 0.064 | OK |   |
| 634 | 2026-06-09 | CC-80-B | FV25-077-01 | 0.052 | OK |   |
| 635 | 2026-06-09 | CC-80-B | FV25-077-01 | 0.06 | OK |   |
| 636 | 2026-06-09 | CC-80-B | FV25-077-01 | 0.072 | OK |   |
| 637 | 2026-06-09 | CC-80-B | FV25-077-01 | 0.051 | OK |   |
| 638 | 2026-06-09 | CC-80-B | FV25-077-01 | 0.047 | OK |   |
| 639 | 2026-06-09 | CC-80-B | FV25-077-01 | 0.05 | OK |   |
| 640 | 2026-06-09 | CC-80-B | FV25-077-01 | 0.059 | OK |   |
| 641 | 2026-06-09 | CC-80-B | FV25-077-01 | 0.048 | OK |   |
| 642 | 2026-06-09 | HN-80-13 | FV-SAMPLE-3306 | 0.206 | OK |   |
| 643 | 2026-06-09 | HN-80-13 | FV-SAMPLE-3306 | 0.191 | OK |   |
| 644 | 2026-06-09 | HN-80-13 | FV-SAMPLE-3306 | 0.181 | OK |   |
| 645 | 2026-06-09 | HN-80-13 | FV-SAMPLE-3306 | 0.472 | REDO | bubble at joint |
| 646 | 2026-06-09 | HN-80-13 | FV-SAMPLE-3306 | 0.163 | OK | redo of 645 |
| 647 | 2026-06-09 | HN-80-13 | FV-SAMPLE-3306 | 0.199 | OK |   |
| 648 | 2026-06-09 | HN-80-13 | FV-SAMPLE-3306 | 0.153 | OK |   |
| 649 | 2026-06-09 | HN-80-13 | FV-SAMPLE-3306 | 0.206 | OK |   |
| 650 | 2026-06-09 | HN-80-13 | FV-SAMPLE-3306 | 0.189 | OK |   |
| 651 | 2026-06-09 | HN-80-13 | FV-SAMPLE-3306 | 0.163 | OK |   |
| 652 | 2026-06-09 | HN-80-13 | FV-SAMPLE-3306 | 0.171 | OK |   |
| 653 | 2026-06-10 | HN-80-16 | FV-SAMPLE-3307 | 0.238 | OK |   |
| 654 | 2026-06-10 | HN-80-16 | FV-SAMPLE-3307 | 0.232 | OK |   |
| 655 | 2026-06-10 | HN-80-16 | FV-SAMPLE-3307 | 0.285 | OK |   |
| 656 | 2026-06-10 | HN-80-16 | FV-SAMPLE-3307 | 0.278 | OK |   |
| 657 | 2026-06-10 | HN-80-16 | FV-SAMPLE-3307 | 0.282 | OK |   |
| 658 | 2026-06-10 | HN-80-16 | FV-SAMPLE-3307 | 0.276 | OK |   |
| 659 | 2026-06-10 | HN-80-16 | FV-SAMPLE-3307 | 0.244 | OK |   |
| 660 | 2026-06-10 | HN-80-16 | FV-SAMPLE-3307 | 0.273 | OK |   |
| 661 | 2026-06-10 | HN-80-16 | FV-SAMPLE-3307 | 0.288 | OK |   |
| 662 | 2026-06-10 | HN-80-16 | FV-SAMPLE-3307 | 0.234 | OK |   |

**Sheet: Coil builds**

| Finished coil insertion loss, lead to lead, both splices included, 1550.12 nm |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Coil S/N | Winding drawing | Barrel OD (mm) | Fiber | FVF lot | Wound | Insertion loss (dB) | Remark |
| H20-0187 | CCB-DWG-0388 | 20 | CC-80-B | FV25-077-01 | 2026-03-11 | 0.15 | Standard sonde, shipped |
| H20-0188 | CCB-DWG-0388 | 20 | CC-80-B | FV25-077-01 | 2026-03-11 | 0.14 | Standard sonde, shipped |
| H12-P01 | CCB-DWG-0412 | 12 | CC-80-B | FV25-077-01 | 2026-07-14 | 3.2 | Slim pilot |
| H12-P02 | CCB-DWG-0412 | 12 | CC-80-B | FV25-077-01 | 2026-07-14 | 3.43 | Slim pilot |
| H12-P03 | CCB-DWG-0412 | 12 | CC-80-B | FV25-077-01 | 2026-07-15 | 3.35 | Slim pilot |
| H12-P04 | CCB-DWG-0412 | 12 | HN-80-13 | FV-SAMPLE-3306 | 2026-07-22 | 0.38 | Slim pilot, catalog fiber |
| H12-P05 | CCB-DWG-0412 | 12 | HN-80-13 | FV-SAMPLE-3306 | 2026-07-22 | 0.39 | Slim pilot, catalog fiber |

## CCB-DWG-0412\_slim\_coil\_winding.pdf

[Open the file](inputs/CCB-DWG-0412_slim_coil_winding.pdf) · PDF, 50 KB

```
SIDE VIEW (enlarged)
26.35 winding
32.35
Ø12.00 ± 0.02
barrel
Ø16.0 flange
A
6061-T6, hollow, wall per CCB-DWG-0410
DETAIL A (not to scale): 4 layers, wound nested
barrel surface, r = 6.000
layer 1
layer 2
layer 3
layer 4
0.170 pitch
WINDING TABLE
Layer
Turns
Center radius (mm)
Fiber length (m)
1
155
6.083
5.92
2
155
6.224
6.06
3
155
6.365
6.20
4
155
6.507
6.34
Total
620
24.52
NOTES
1.  All dimensions in mm. Radii are to the fiber center.
2.  Coil fiber: CC-80, 80 µm cladding, 165 µm coating. Revision per build record.
3.  Both ends leave the barrel on a ramp that opens to 25 mm radius. No added bend loss from the ramps.
4.  Splice each end to G.657.A1 lead with fusion program 14. Two splices per coil. Splice trays at 25 mm radius.
5.  Coil insertion loss, lead to lead at 1550.12 nm, both splices included: 0.35 dB max.
6.  Coil fiber must be single mode at the operating wavelength: 2 m fiber cutoff 1480 nm max, every lot accepted.
7.  Winding tension 10 g. Service -20 to 125 °C.
Crow Creek Borehole Seismic LLC    Cheyenne, WY
SENSING COIL WINDING, SLIM SONDE (43 mm OD)
Drawn: A. Rios   2026-07-02
Drawing CCB-DWG-0412
Checked: R. Schmidt   2026-07-06
Rev A
Sheet 1 of 1
```

## FVF-CAP-26\_capability\_sheet.pdf

[Open the file](inputs/FVF-CAP-26_capability_sheet.pdf) · PDF, 46 KB

```
--- page 1 of 2 ---
FVF-CAP-26
Page 1
Farmington Valley Fiber Works
Avon, Connecticut. Custom silica fiber, 60 to 400 µm cladding.
Capability sheet FVF-CAP-26: single-mode, small-lot
Effective 1 January 2026. Replaces FVF-CAP-25.
1. What we make
MCVD preforms with a GeO2-doped silica core and matched undoped silica cladding. Step-index profiles only.
We do not run fluorine, so depressed-clad, trench and W profiles are not available from this line.
2. Design range and tolerances
Parameter
Range
Tolerance, lot to lot
Specify to nearest
Core Δn
0.0040 to 0.0220
± 0.0005
0.0001
Core diameter in fiber
3.0 to 12.0 µm
± 0.12 µm (at 80 µm cladding)
0.05 µm
Cladding diameter
80 or 125 µm
± 1 µm
standard
Cladding non-circularity
1.0 % max
Core/clad concentricity error
0.5 µm max
Core Δn and core diameter vary independently from lot to lot. Any fiber inside both tolerances is a
conforming lot and will be shipped. The MFD, cutoff and bend limits on form FVF-F-014 must therefore admit
every fiber inside the two tolerances. We return forms whose windows are tighter than that.
3. Conventions
Δn is n(core) minus n(clad) at 1550 nm, with undoped silica at n = 1.4440. Core diameter and Δn are
equivalent-step-index values for the drawn fiber; we correct for draw tension and the center dip when we
build the preform, so customers need not.
Fiber cutoff is measured on 2 m of fiber per TIA-455-80 and comes out shorter than the theoretical LP11
cutoff of the step profile. MFD is Petermann II, variable aperture, at 1550 nm.
4. Attenuation we will guarantee at 1550 nm (80 µm cladding)
Core Δn
Maximum attenuation
up to 0.0100
0.8 dB/km
above 0.0100, up to 0.0140
1.1 dB/km
above 0.0140, up to 0.0180
1.6 dB/km
above 0.0180
quoted case by case
5. Bend acceptance test
One test per lot at 1550 nm, single layer on a steel mandrel. Mandrels in stock: 8, 10, 12, 16, 20 and 25 mm
OD. Up to 100 turns. Our measurement floor is 0.02 dB, so please set a limit of 0.05 dB or more.
6. Preforms and draw
Finished preform OD is 20.0 mm for all 80 µm fibers. Cladding to core proportions carry through the draw
unchanged. One preform yields up to 9 km of 80 µm fiber. Pieces are 1 km or longer unless agreed.

--- page 2 of 2 ---
FVF-CAP-26
Page 2
7. Coatings and proof test for 80 µm fiber
Coating
Max service temperature
OD
Standard dual acrylate
85 °C
165 ± 5 µm
High-temperature dual acrylate
150 °C
165 ± 5 µm
Polyimide
300 °C
100 ± 3 µm
Proof test is 100 or 200 kpsi, full length.
8. Scheduling
Preform slots open every second Monday. A form received complete by the Thursday before goes into that
slot. Draw and test take about six weeks from the slot. Contact: Gloria Soto,
gsoto@farmingtonvalleyfiber.com.
```

## FVF-F-014\_custom\_fiber\_request\_BLANK.docx

[Open the file](inputs/FVF-F-014_custom_fiber_request_BLANK.docx) · Word document, 38 KB

**Farmington Valley Fiber Works**

**Custom Single-Mode Fiber Request**

Form FVF-F-014, rev 5. Conventions, tolerances and test options are in capability sheet FVF-CAP-26. Send the completed form to orders@farmingtonvalleyfiber.com. FVF quotes and draws from this form alone, so every line needs an entry.

| **1 Customer and fiber** |                                       |     |
|--------------------------|---------------------------------------|-----|
| 1a                       | Customer                              |     |
| 1b                       | Engineering contact (name, email)     |     |
| 1c                       | Customer fiber name and revision      |     |
| 1d                       | Replaces (name, revision)             |     |
| 1e                       | Application and smallest service bend |     |

| **2 Core and index profile** |                                                    |     |
|------------------------------|----------------------------------------------------|-----|
| 2a                           | Profile type                                       |     |
| 2b                           | Core material / cladding material                  |     |
| 2c                           | Core Δn, nominal and tolerance                     |     |
| 2d                           | Core diameter in fiber, nominal and tolerance (µm) |     |
| 2e                           | NA, nominal (calculated)                           |     |
| 2f                           | Core V number at operating wavelength, nominal     |     |

| **3 Optical windows** |                                                      |     |
|-----------------------|------------------------------------------------------|-----|
| 3a                    | Operating wavelength (nm)                            |     |
| 3b                    | MFD at 1550 nm, Petermann II: nominal, min, max (µm) |     |
| 3c                    | Fiber cutoff, 2 m: nominal, min, max (nm)            |     |
| 3d                    | Attenuation at 1550 nm, max (dB/km)                  |     |

| **4 Bend acceptance test (one per lot)** |                                     |     |
|------------------------------------------|-------------------------------------|-----|
| 4a                                       | Mandrel OD (mm) and number of turns |     |
| 4b                                       | Max added loss at 1550 nm (dB)      |     |

| **5 Glass and coating** |                                         |     |
|-------------------------|-----------------------------------------|-----|
| 5a                      | Cladding diameter (µm)                  |     |
| 5b                      | Cladding non-circularity, max (%)       |     |
| 5c                      | Core/clad concentricity error, max (µm) |     |
| 5d                      | Coating type and OD (µm)                |     |
| 5e                      | Proof test (kpsi)                       |     |

| **6 Preform** |                                        |     |
|---------------|----------------------------------------|-----|
| 6a            | Finished preform OD (mm)               |     |
| 6b            | Core diameter in finished preform (mm) |     |
| 6c            | Core/clad diameter ratio               |     |

| **7 Order** |                                       |     |
|-------------|---------------------------------------|-----|
| 7a          | Total length and minimum piece length |     |
| 7b          | Needed by                             |     |
| 7c          | Released by / date                    |     |

**8 Target index profile**

Plot of Δn against radius, 0 to 40 µm, with the nominal core edge marked.

|     |
|-----|
