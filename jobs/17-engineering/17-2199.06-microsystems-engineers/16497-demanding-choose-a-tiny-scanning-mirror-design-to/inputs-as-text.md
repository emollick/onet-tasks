# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FW\_MM4\_package\_quote\_and\_cost\_rules.eml

[Open the file](inputs/FW_MM4_package_quote_and_cost_rules.eml) · email, 2 KB

```
From: Omar Campbell <ocampbell@guanellaranging.com>
To: Folake Kennedy <fkennedy@guanellaranging.com>
Cc: Amy Mejia <amejia@guanellaranging.com>
Date: Wed, 06 May 2026 09:14:22 -0600
Subject: FW: MM4 package quote, and cost rules

Folake,

Package numbers are in from Palo Verde, below. Wafer side is Tierra Alta quote Q26-0417.

Cost rules from Finance for MM4:
- Programme is 5,400 accepted modules over three years, about 1,800 a year.
- All non-recurring cost is spread over those 5,400.
- We can buy die ahead and bank them. No carrying cost needs to be added.
- Unused die are worth nothing.
- Our own final test is $6.10 for each assembled module we test. Allow 2 % fallout there, for either package.

Tierra Alta is also holding a process change notice they sent me last fall. I filed it in the same folder.

Omar

-----Original Message-----
From: Samantha Soto <ssoto@paloverdehermetic.com>
Sent: Tuesday, May 5, 2026 4:37 PM
To: Omar Campbell <ocampbell@guanellaranging.com>
Subject: MM4 package quote PV-2611

Hi Omar,

Both options use the same 9 x 9 mm ceramic carrier and coated window. Any die up to 3.5 x 8.0 mm fits.

Option 1, sealed in dry air at 1 atm
  Assembly: $14.60 per die started
  Assembly yield: 97 %
  Tooling, one time: $6,500

Option 2, sealed at 5 mbar with getter
  Assembly: $43.80 per die started
  Assembly yield: 90 %
  Tooling and seal development, one time: $21,000

You supply tested or untested die on tape frame. We do not test frequency. A die that is out of your frequency range is billed like any other.
Prices hold for 2,000 to 8,000 die started over the life of the order.

Samantha Soto
Palo Verde Hermetic Packaging, Tempe, AZ
```

## MM4-REQ-003\_revC.docx

[Open the file](inputs/MM4-REQ-003_revC.docx) · Word document, 38 KB

MM4-REQ-003, revision C. Owner: Amy Mejia, Systems. Released 2026-04-20.

#### 1. Use

The MM4 mirror is the fast axis of the GS-7 handheld scanner for underground mine survey. It replaces the spinning prism in the GS-5. A motor turns the head for the slow axis. The mirror sweeps the outgoing 905 nm beam only; the receiver stares. The mirror is a resonant, comb-driven, single axis device. The combs are self aligned and the drive is parametric, so the mirror starts from rest without an offset electrode.

#### 2. Requirements

Class S must be met by the design released to tape-out. Class T is a target. The VP Engineering can waive a T item in writing. S items are not waived for the GS-7.

| **ID** | **Requirement**                                                                                                              | **Value**                                                                                            | **Class** |
|--------|------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------|-----------|
| R1     | Usable field of view, optical, full angle. Usable means the part of the sweep where scan speed is at least 50 % of its peak. | 40 deg                                                                                               | S         |
| R2     | Line rate, both sweep directions used                                                                                        | 4,000 lines/s or more                                                                                | S         |
| R3     | Scan resonance, every shipped unit, -20 to +50 C. The controller does not lock outside this range.                           | 2,000 to 2,240 Hz                                                                                    | S         |
| R4     | Other suspension modes                                                                                                       | None within ±10 % of the scan frequency or of the drive frequency, and none below the scan frequency | S         |
| R5     | Drive voltage at full amplitude, peak                                                                                        | 110 V or less                                                                                        | S         |
| R6     | Moving flatness: largest surface departure from the best-fit plane over the central 1.8 mm, at full amplitude                | 100 nm or less                                                                                       | S         |
| R7     | Static radius of curvature, either sign                                                                                      | 5 m or more                                                                                          | S         |
| R8     | Hinge stress at full amplitude                                                                                               | Within foundry design rule                                                                           | S         |
| R9     | Process capability on R3, across production lots, before any screening                                                       | Cpk 1.33 or more                                                                                     | T         |
| R10    | Cost of an accepted mirror module, non-recurring cost included, over the whole programme                                     | \$48 or less                                                                                         | T         |

#### 3. Notes

- R3. The range is set by the point spacing at the sweep center at the top end and by R2 at the bottom. The controller measures and follows each unit inside the range, so units need not match one another.

- R5. The driver board is common with the GS-5 range finder and is already certified for use in gassy mines. A higher voltage would reopen that certificate.

- R6. The beam is collimated at the factory with the mirror at rest. There is no focus adjustment during a sweep.

- The module may be packaged in air or at low pressure. Both packages fit the head. Low pressure is allowed if a design needs it.

- Programme volume and cost rules are held by Supply Chain.

#### 4. Revision history

| **Rev** | **Date**   | **Change**                                                                                 |
|---------|------------|--------------------------------------------------------------------------------------------|
| A       | 2026-01-29 | First issue                                                                                |
| B       | 2026-03-11 | R3 upper end lowered from 2,400 to 2,240 Hz after point spacing review. R5 added.          |
| C       | 2026-04-20 | R1 definition of usable sweep added. R9 changed from S to T. R10 raised from \$45 to \$48. |

## MM4\_concept\_geometry\_r0.4.xlsx

[Open the file](inputs/MM4_concept_geometry_r0.4.xlsx) · Excel workbook, 8 KB

**Sheet: Geometry**

| MM4 scan mirror: concept geometry, frozen for down-select |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| M. Mendez, layout rev 0.4, 2026-05-05. All lateral dimensions as drawn on the mask, no bias applied. |   |   |   |   |   |   |
| Parameter | Unit | MM4-A | MM4-B | MM4-C | MM4-D | MM4-E |
| SOI device layer | um | 50 | 30 | 50 | 75 | 50 |
| Mirror plate diameter | um | 2000 | 2000 | 2000 | 2000 | 2000 |
| Hinge width, w | um | 25.2 | 34 | 32 | 24.2 | 22 |
| Hinge length, L (each of 2) | um | 1360 | 1670 | 2290 | 1300 | 890 |
| Comb fingers, total moving | - | 144 | 208 | 208 | 190 | 208 |
| Finger length | um | 80 | 110 | 105 | 120 | 105 |
| Finger engaged length at rest | um | 65 | 95 | 90 | 105 | 90 |
| Finger width | um | 8 | 8 | 8 | 8 | 8 |
| Comb gap | um | 4 | 4 | 4 | 5 | 4 |
| Die outline X | mm | 3.1 | 3.2 | 3.2 | 3.2 | 3.2 |
| Die outline Y | mm | 5.8 | 6.4 | 7.7 | 5.7 | 4.9 |
| 1. Two identical straight hinges on the scan axis, plate in the middle, far ends anchored to the frame. Hinge axis parallel to the wafer flat. |   |   |   |   |   |   |
| 2. Moving fingers are radial around the rim, clear of the hinges. Nearest finger to the scan axis sits 0.6 mm off it. Each moving finger has a fixed finger on both sides. |   |   |   |   |   |   |
| 3. Moving and fixed combs are the same device layer (self aligned, no offset). Single drive phase, all fingers wired together. |   |   |   |   |   |   |
| 4. Hinge length is the only dimension still open. The frame opening takes up the change, so the die outline stays as listed for hinge changes up to 300 um either way. |   |   |   |   |   |   |
| 5. Plate is solid (no etch holes, no backside rib). Handle is open under the plate and combs. Top side metal on plate only, per PG-12. |   |   |   |   |   |   |

**Sheet: Layout extract**

| Mass properties from layout extract |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Nominal device layer, silicon 2329 kg/m3, fingers at drawn width. Hinges excluded. Inertia about mirror centre. |   |   |   |   |   |   |
| Parameter | Unit | MM4-A | MM4-B | MM4-C | MM4-D | MM4-E |
| Plate mass | kg | 0 | 0 | 0 | 0 | 0 |
| Moving finger mass | kg | 0 | 0 | 0 | 0 | 0 |
| Plate inertia about scan axis | kg m2 | 0 | 0 | 0 | 0 | 0 |
| Finger inertia about scan axis | kg m2 | 0 | 0 | 0 | 0 | 0 |
| Total inertia about scan axis | kg m2 | 0 | 0 | 0 | 0 | 0 |
| Total inertia about wafer normal | kg m2 | 0 | 0 | 0 | 0 | 0 |

**Sheet: Origin**

| Concept | Came from | Idea |
|---|---|---|
| MM4-A | Run 1 carry-over | Closest to the Run 1 mirror. Fewest fingers, least layout risk. |
| MM4-B | S. Singh | Thin layer, hinge wider than it is thick, so width errors matter less. |
| MM4-C | S. Singh | Wide long hinge, same reason as B but keeps the 50 um layer. |
| MM4-D | M. Mendez | Thick layer for a stiff plate and more comb area. 5 um gap because PG-12 limits trench aspect ratio. |
| MM4-E | J. Hansen | Short narrow hinge, smallest die. |

## TA\_PCM\_DRIE\_export\_2025-02\_2026-04.csv

[Open the file](inputs/TA_PCM_DRIE_export_2025-02_2026-04.csv) · CSV table, 12 KB

| lot | etch\_date | etch\_tool | soi\_nom\_um | wafer | site | x\_mm | y\_mm | cd\_top\_20um\_line | soi\_thk\_um | remark |
|---|---|---|---|---|---|---|---|---|---|---|
| TA25031 | 2025-02-19 | DRIE-1 | 50 | 2 | C | 0 | 0 | 19.71 | 50.31 |   |
| TA25031 | 2025-02-19 | DRIE-1 | 50 | 2 | N | 0 | 55 | 19.31 | 50.19 |   |
| TA25031 | 2025-02-19 | DRIE-1 | 50 | 2 | E | 55 | 0 | 19.48 | 50.26 |   |
| TA25031 | 2025-02-19 | DRIE-1 | 50 | 2 | S | 0 | -55 | 19.57 | 50.11 |   |
| TA25031 | 2025-02-19 | DRIE-1 | 50 | 2 | W | -55 | 0 | 19.36 | 50.18 |   |
| TA25031 | 2025-02-19 | DRIE-1 | 50 | 7 | C | 0 | 0 | 19.72 | 49.80 |   |
| TA25031 | 2025-02-19 | DRIE-1 | 50 | 7 | N | 0 | 55 | 19.54 | 49.96 |   |
| TA25031 | 2025-02-19 | DRIE-1 | 50 | 7 | E | 55 | 0 | 19.54 | 49.92 |   |
| TA25031 | 2025-02-19 | DRIE-1 | 50 | 7 | S | 0 | -55 | 19.42 | 50.01 |   |
| TA25031 | 2025-02-19 | DRIE-1 | 50 | 7 | W | -55 | 0 | 19.57 | 49.85 |   |
| TA25031 | 2025-02-19 | DRIE-1 | 50 | 11 | C | 0 | 0 | 19.61 | 49.96 |   |
| TA25031 | 2025-02-19 | DRIE-1 | 50 | 11 | N | 0 | 55 | 19.34 | 50.09 |   |
| TA25031 | 2025-02-19 | DRIE-1 | 50 | 11 | E | 55 | 0 | 19.33 | 49.83 |   |
| TA25031 | 2025-02-19 | DRIE-1 | 50 | 11 | S | 0 | -55 | 19.37 | 50.26 |   |
| TA25031 | 2025-02-19 | DRIE-1 | 50 | 11 | W | -55 | 0 | 19.32 | 50.04 |   |
| TA25044 | 2025-03-27 | DRIE-1 | 50 | 2 | C | 0 | 0 | 19.86 | 50.13 |   |
| TA25044 | 2025-03-27 | DRIE-1 | 50 | 2 | N | 0 | 55 | 19.75 | 49.87 |   |
| TA25044 | 2025-03-27 | DRIE-1 | 50 | 2 | E | 55 | 0 | 19.59 | 50.02 |   |
| TA25044 | 2025-03-27 | DRIE-1 | 50 | 2 | S | 0 | -55 | 19.65 | 49.99 |   |
| TA25044 | 2025-03-27 | DRIE-1 | 50 | 2 | W | -55 | 0 | 19.61 | 50.04 |   |
| TA25044 | 2025-03-27 | DRIE-1 | 50 | 7 | C | 0 | 0 | 19.79 | 50.02 |   |
| TA25044 | 2025-03-27 | DRIE-1 | 50 | 7 | N | 0 | 55 | 19.56 | 50.02 |   |
| TA25044 | 2025-03-27 | DRIE-1 | 50 | 7 | E | 55 | 0 | 19.71 | 50.02 |   |
| TA25044 | 2025-03-27 | DRIE-1 | 50 | 7 | S | 0 | -55 | 19.54 | 50.27 |   |
| TA25044 | 2025-03-27 | DRIE-1 | 50 | 7 | W | -55 | 0 | 19.63 | 50.04 |   |
| TA25044 | 2025-03-27 | DRIE-1 | 50 | 11 | C | 0 | 0 | 19.65 | 49.81 |   |
| TA25044 | 2025-03-27 | DRIE-1 | 50 | 11 | N | 0 | 55 | 19.31 | 49.99 |   |
| TA25044 | 2025-03-27 | DRIE-1 | 50 | 11 | E | 55 | 0 | 19.57 | 49.79 |   |
| TA25044 | 2025-03-27 | DRIE-1 | 50 | 11 | S | 0 | -55 | 19.32 | 49.85 |   |
| TA25044 | 2025-03-27 | DRIE-1 | 50 | 11 | W | -55 | 0 | 19.46 | 49.60 |   |
| TA25058 | 2025-04-30 | DRIE-1 | 30 | 2 | C | 0 | 0 | 19.87 | 30.08 |   |
| TA25058 | 2025-04-30 | DRIE-1 | 30 | 2 | N | 0 | 55 | 19.48 | 30.06 |   |
| TA25058 | 2025-04-30 | DRIE-1 | 30 | 2 | E | 55 | 0 | 19.61 | 30.03 |   |
| TA25058 | 2025-04-30 | DRIE-1 | 30 | 2 | S | 0 | -55 | 19.43 | 29.91 |   |
| TA25058 | 2025-04-30 | DRIE-1 | 30 | 2 | W | -55 | 0 | 19.22 | 30.14 |   |
| TA25058 | 2025-04-30 | DRIE-1 | 30 | 7 | C | 0 | 0 | 19.56 | 29.93 |   |
| TA25058 | 2025-04-30 | DRIE-1 | 30 | 7 | N | 0 | 55 | 19.32 | 30.04 |   |
| TA25058 | 2025-04-30 | DRIE-1 | 30 | 7 | E | 55 | 0 | 19.45 | 30.04 |   |
| TA25058 | 2025-04-30 | DRIE-1 | 30 | 7 | S | 0 | -55 | 19.34 | 29.98 |   |
| TA25058 | 2025-04-30 | DRIE-1 | 30 | 7 | W | -55 | 0 | 19.19 | 29.85 |   |
| TA25058 | 2025-04-30 | DRIE-1 | 30 | 11 | C | 0 | 0 | 19.58 | 30.04 |   |
| TA25058 | 2025-04-30 | DRIE-1 | 30 | 11 | N | 0 | 55 | 19.14 | 30.10 |   |
| TA25058 | 2025-04-30 | DRIE-1 | 30 | 11 | E | 55 | 0 | 19.20 | 29.97 |   |
| TA25058 | 2025-04-30 | DRIE-1 | 30 | 11 | S | 0 | -55 | 19.23 | 30.09 |   |
| TA25058 | 2025-04-30 | DRIE-1 | 30 | 11 | W | -55 | 0 | 19.22 | 29.95 |   |
| TA25067 | 2025-05-22 | DRIE-1 | 75 | 2 | C | 0 | 0 | 19.81 | 74.85 |   |
| TA25067 | 2025-05-22 | DRIE-1 | 75 | 2 | N | 0 | 55 | 19.62 | 75.04 |   |
| TA25067 | 2025-05-22 | DRIE-1 | 75 | 2 | E | 55 | 0 | 19.58 | 75.09 |   |
| TA25067 | 2025-05-22 | DRIE-1 | 75 | 2 | S | 0 | -55 | 19.57 | 75.02 |   |
| TA25067 | 2025-05-22 | DRIE-1 | 75 | 2 | W | -55 | 0 | 19.49 | 74.97 |   |
| TA25067 | 2025-05-22 | DRIE-1 | 75 | 7 | C | 0 | 0 | 19.64 | 74.93 |   |
| TA25067 | 2025-05-22 | DRIE-1 | 75 | 7 | N | 0 | 55 | 19.41 | 74.84 |   |
| TA25067 | 2025-05-22 | DRIE-1 | 75 | 7 | E | 55 | 0 | 19.21 | 74.92 |   |
| TA25067 | 2025-05-22 | DRIE-1 | 75 | 7 | S | 0 | -55 | 19.50 | 74.75 |   |
| TA25067 | 2025-05-22 | DRIE-1 | 75 | 7 | W | -55 | 0 | 19.47 | 74.89 |   |
| TA25067 | 2025-05-22 | DRIE-1 | 75 | 11 | C | 0 | 0 | 19.85 | 75.06 |   |
| TA25067 | 2025-05-22 | DRIE-1 | 75 | 11 | N | 0 | 55 | 19.47 | 75.02 |   |
| TA25067 | 2025-05-22 | DRIE-1 | 75 | 11 | E | 55 | 0 | 19.44 | 74.94 |   |
| TA25067 | 2025-05-22 | DRIE-1 | 75 | 11 | S | 0 | -55 | 19.42 | 74.75 |   |

… (181 more rows in the original file)

## TA\_PCM\_sidewall\_xsection.csv

[Open the file](inputs/TA_PCM_sidewall_xsection.csv) · CSV table, 1 KB

| lot | soi\_nom\_um | etch\_tool | wafer | site | angle\_left\_deg | angle\_right\_deg |
|---|---|---|---|---|---|---|
| TA25031 | 50 | DRIE-1 | 2 | C | 0.43 | 0.42 |
| TA25031 | 50 | DRIE-1 | 11 | E | 0.41 | 0.44 |
| TA25044 | 50 | DRIE-1 | 2 | C | 0.48 | 0.48 |
| TA25044 | 50 | DRIE-1 | 11 | E | 0.46 | 0.5 |
| TA25058 | 30 | DRIE-1 | 2 | C | 0.45 | 0.43 |
| TA25058 | 30 | DRIE-1 | 11 | E | 0.43 | 0.47 |
| TA25067 | 75 | DRIE-1 | 2 | C | 0.46 | 0.48 |
| TA25067 | 75 | DRIE-1 | 11 | E | 0.5 | 0.5 |
| TA25083 | 50 | DRIE-1 | 2 | C | 0.43 | 0.38 |
| TA25083 | 50 | DRIE-1 | 11 | E | 0.46 | 0.44 |
| TA25096 | 50 | DRIE-1 | 2 | C | 0.45 | 0.44 |
| TA25096 | 50 | DRIE-1 | 11 | E | 0.47 | 0.44 |
| TA25102 | 30 | DRIE-1 | 2 | C | 0.49 | 0.46 |
| TA25102 | 30 | DRIE-1 | 11 | E | 0.43 | 0.44 |
| TA25115 | 50 | DRIE-1 | 2 | C | 0.41 | 0.44 |
| TA25115 | 50 | DRIE-1 | 11 | E | 0.41 | 0.44 |
| TA25131 | 50 | DRIE-3 | 2 | C | 0.92 | 0.97 |
| TA25131 | 50 | DRIE-3 | 11 | E | 0.97 | 0.95 |
| TA25138 | 75 | DRIE-3 | 2 | C | 1.04 | 1.0 |
| TA25138 | 75 | DRIE-3 | 11 | E | 1.04 | 1.02 |
| TA26004 | 50 | DRIE-3 | 2 | C | 0.95 | 0.96 |
| TA26004 | 50 | DRIE-3 | 11 | E | 0.96 | 0.98 |
| TA26011 | 30 | DRIE-3 | 2 | C | 0.91 | 0.86 |
| TA26011 | 30 | DRIE-3 | 11 | E | 0.9 | 0.9 |
| TA26019 | 50 | DRIE-3 | 2 | C | 1.06 | 1.09 |
| TA26019 | 50 | DRIE-3 | 11 | E | 1.03 | 1.06 |
| TA26023 | 75 | DRIE-3 | 2 | C | 0.97 | 0.95 |
| TA26023 | 75 | DRIE-3 | 11 | E | 0.94 | 0.96 |
| TA26031 | 50 | DRIE-3 | 2 | C | 1.11 | 1.15 |
| TA26031 | 50 | DRIE-3 | 11 | E | 1.16 | 1.17 |
| TA26036 | 30 | DRIE-3 | 2 | C | 0.98 | 0.96 |
| TA26036 | 30 | DRIE-3 | 11 | E | 1.01 | 0.97 |

## TA\_PCN-2025-07\_DRIE\_tool\_change.pdf

[Open the file](inputs/TA_PCN-2025-07_DRIE_tool_change.pdf) · PDF, 3 KB

```
Tierra Alta Microfabrication    PCN-2025-07
Page 1
Process change notice PCN-2025-07
Issued
To
Effective
2025-10-20
Omar Campbell, Supply Chain, Guanella Ranging Systems
Lots starting device DRIE on or
after 2025-11-03
Dear customer,
Our DRIE-1 etcher has reached end of support. All device layer etching for PG-12 moves to DRIE-3. DRIE-1 is
withdrawn from production on the effective date and will not be available for repeat orders.
What changes
Item
DRIE-1
DRIE-3
Loss of line width at top surface, typical
0.5 um
1.4 um
Lot mean accepted if within
± 0.4 um of typical
± 1.0 um of typical
Sidewall, per side, re-entrant
0.45 deg
1.0 ± 0.3 deg
Etch rate, 50 um layer
3.1 um/min
6.4 um/min
What does not change
Layer options, design rules and the within-wafer figures in PG-12 Table 2. PG-12 will be reissued at its next
scheduled revision.
Customer action
None required if the values above are acceptable. Please raise any concern within 30 days. PCM data for lots
run on either tool is available from your account contact.
Process Integration
Tierra Alta Microfabrication, Albuquerque, New Mexico
```

## TA\_PG-12\_SOI\_optical\_process\_guide.pdf

[Open the file](inputs/TA_PG-12_SOI_optical_process_guide.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Tierra Alta Microfabrication, Albuquerque NM    PG-12 rev 5, 2024-11-18    Customer copy, uncontrolled when printed
Page 1
PG-12 Deep-etched SOI process for optical devices
Customer design guide, revision 5, 18 November 2024
1. Process summary
Single device layer SOI, 150 mm wafers. Front side metal by evaporation and lift-off, device layer deep reactive
ion etch (DRIE) to the buried oxide, handle etch from the back, vapor HF release. Wafers are (100) with the
primary flat along <110>. Device layer is p-type, 0.01 to 0.02 ohm cm.
Step
Operation
Notes
1
Incoming SOI inspection
Thickness map, 5 sites per wafer, two wafers per lot
2
Metal lift-off
Cr/Au, plate and bond pads only
3
Device layer DRIE
Switched process, stops on buried oxide. Scan combs and hinges etched
together
4
Handle DRIE
Open under moving parts
5
Vapor HF release
Buried oxide 2 um
6
PCM and visual inspection
PCM data supplied per lot on request
7
Wafer-level electrical or resonance
test
Optional, see quotation
8
Dicing
Laser, non-contact
2. Device layers and dimensional control
Table 1. Device layer
30 um
50 um
75 um
Thickness, all sites
30 ± 0.5 um
50 ± 0.5 um
75 ± 0.5 um
Buried oxide
2 um
2 um
2 um
Handle
400 um
400 um
400 um
Table 2. Within-wafer control, 3 sigma
Value
Line width, device layer DRIE
± 0.5 um
Device layer thickness
± 0.5 um
Front to back alignment
± 3 um
Lines etch narrower than drawn. The loss at the top surface is the same for every line wider than 5 um, and a
gap beside a line opens by the same amount. Tierra Alta does not bias customer data in mask preparation.
Customers who want a compensated mask should supply compensated data.
Width is measured at the top surface on a 20 um drawn line at five sites per wafer (PCM column
cd_top_20um_line). Sidewall angle is taken from cross sections, two per lot, and is reported per side from
vertical. Positive means the sidewall is re-entrant: the line is narrower at the bottom than at the top.
3. Films
Table 3. Front metal
Value
Stack
Cr 10 nm / Au 90 nm, 100 nm total
Average stress, as released, 20 C
120 ± 20 MPa tensile
Reflectance at 905 nm
> 96 %

--- page 2 of 2 ---
Tierra Alta Microfabrication, Albuquerque NM    PG-12 rev 5, 2024-11-18    Customer copy, uncontrolled when printed
Page 2
4. Design rules
Rule
Limit
Minimum line, device layer
5 um
Minimum gap, device layer
3 um, and not less than device layer thickness / 15
Nominal hinge shear stress at full amplitude
450 MPa maximum, with a 10 um fillet at each hinge end
Street between dies
100 um
Edge exclusion
5 mm all round; whole die must sit inside
Release and visual yield for mirror die up to 30 mm2 runs at 85 % of whole die. This is a planning figure and
does not include any customer electrical or frequency limit.
5. Data Tierra Alta does not supply
Elastic constants, damping and fatigue data are the responsibility of the customer. Orientation of the device
relative to the wafer flat is set by the customer in the layout.
```

## TA\_quote\_Q26-0417\_MM4.pdf

[Open the file](inputs/TA_quote_Q26-0417_MM4.pdf) · PDF, 3 KB

```
Tierra Alta Microfabrication    Quotation Q26-0417    Prices in USD, valid to 2026-07-31
Page 1
Quotation Q26-0417
Customer
Attention
Date
Reference
Guanella Ranging Systems, Denver CO
Omar Campbell
2026-04-28
MM4 scan mirror, PG-12 flow, 150
mm
Non-recurring
Item
Price
Mask set, 4 layers, and flow setup. Same price for any device layer
$58,500
Wafers, PG-12 flow, per wafer out
Device layer
Price per wafer
30 um
$1,780
50 um
$1,720
75 um
$2,240
Minimum release is one lot of 12 wafers. Further releases are in lots of 12 at the same price. All wafers in a lot
see the same DRIE run. Tierra Alta starts two spare wafers and guarantees 12 out.
Back end, per wafer
Item
Price per wafer
Wafer-level resonance test, every die, in air, map supplied
$385
Laser dicing and tape frame
$95
Terms
Lead time 16 weeks for the first lot, 13 weeks for repeats. Finished die may be held in dry nitrogen storage for up
to 48 months at no charge. Lots are accepted on PCM limits in the current process documents. Device
performance, including resonant frequency, is not a ground for rejection. A tighter lot acceptance limit, with a
hold after the device etch, can be quoted on request.
Gross die per wafer is for the customer to determine from the die outline and the PG-12 street and edge rules.
```

## TN-118\_Run1\_mirror\_bench\_test.pdf

[Open the file](inputs/TN-118_Run1_mirror_bench_test.pdf) · PDF, 52 KB

```
Guanella Ranging Systems    TN-118    2025-11-06
Page 1
TN-118 Run 1 mirror bench test
Jessica Hansen, optical test lab. 6 November 2025. Data file: run1_LDV_results.csv
Parts
Run 1 mirrors from Tierra Alta lot TA25096, wafers 2 and 7, 50 um device layer. One plate and comb design with
four hinge widths: 22, 26, 30 and 34 um drawn, all 1270 um long. Six die of each. 2000 um plate, 144 moving
fingers, 80 um long (65 um engaged) and 8 um wide, 4 um drawn gap. Plan view is below; the MM4 concepts
keep the same arrangement.
Method
Laser Doppler vibrometer on the plate rim, die on a ceramic carrier, lab air, 22 C. Scan resonance was read at
under 0.5 deg amplitude with a piezo shaker. Ring-down was started at 12 deg mechanical with the drive cut,
and Q fitted from 12 down to 8 deg. Drive voltage is the peak of a 50 % duty square wave, frequency and phase
locked for largest amplitude, that holds the mirror at 10 deg mechanical (zero to peak).
Results
Hinge drawn, um
Die tested
Comment
22
6
All good
26
5
One mirror stuck to the handle
30
6
All good
34
6
One die with a damaged drive pad, no voltage reading
Amplitude at 10 deg was repeatable to 0.1 deg. Scan resonance moved by less than 0.3 % between small and
full amplitude. Resonance fell by 0.03 % for each 10 C on two die taken to 50 C. No fractures. We did not look
for other modes and did not measure plate flatness in motion.
Not covered
No low-pressure testing. No cross sections were cut from these wafers by us; Tierra Alta holds the PCM data for
the lot.
```

## damping\_cfd\_export.csv

[Open the file](inputs/damping_cfd_export.csv) · CSV table, 1 KB

| geometry | ambient | pressure\_mbar | gap\_um\_as\_meshed | b\_plate\_Nms | b\_comb\_Nms | b\_total\_Nms |
|---|---|---|---|---|---|---|
| RUN1 | air | 1013 | 4 | 6.400e-12 | 3.134e-12 | 9.534e-12 |
| RUN1 | low\_pressure | 5 | 4 | 5.440e-13 | 4.388e-13 | 9.828e-13 |
| MM4-A | air | 1013 | 4 | 6.400e-12 | 3.134e-12 | 9.534e-12 |
| MM4-A | low\_pressure | 5 | 4 | 5.440e-13 | 4.388e-13 | 9.828e-13 |
| MM4-B | air | 1013 | 4 | 6.496e-12 | 3.970e-12 | 1.047e-11 |
| MM4-B | low\_pressure | 5 | 4 | 5.522e-13 | 5.558e-13 | 1.108e-12 |
| MM4-C | air | 1013 | 4 | 6.426e-12 | 6.269e-12 | 1.269e-11 |
| MM4-C | low\_pressure | 5 | 4 | 5.462e-13 | 8.777e-13 | 1.424e-12 |
| MM4-D | air | 1013 | 5 | 6.349e-12 | 8.017e-12 | 1.437e-11 |
| MM4-D | low\_pressure | 5 | 5 | 5.396e-13 | 1.122e-12 | 1.662e-12 |
| MM4-E | air | 1013 | 4 | 6.419e-12 | 6.269e-12 | 1.269e-11 |
| MM4-E | low\_pressure | 5 | 4 | 5.456e-13 | 8.777e-13 | 1.423e-12 |

## mirror\_ROM\_v7.xlsx

[Open the file](inputs/mirror_ROM_v7.xlsx) · Excel workbook, 12 KB

**Sheet: ROM**

| Scan mirror reduced-order model v7 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| S. Singh 2026-05-07. Yellow = input. Correlated to Run 1 (see Run1 tab). |   |   |   |   |   |   |
| Quantity | Unit | MM4-A | MM4-B | MM4-C | MM4-D | MM4-E |
| Device layer t | um | 50 | 30 | 50 | 75 | 50 |
| Hinge width w | um | 25.2 | 34 | 32 | 24.2 | 22 |
| Hinge length L | um | 1360 | 1670 | 2290 | 1300 | 890 |
| Inertia J (layout extract) | kg m2 | 0 | 0 | 0 | 0 | 0 |
| Moving mass m | kg | 0 | 0 | 0 | 0 | 0 |
| Fingers N | - | 144 | 208 | 208 | 190 | 208 |
| Engaged length | um | 65 | 95 | 90 | 105 | 90 |
| Gap | um | 4 | 4 | 4 | 5 | 4 |
| Damping b, air (CFD) | N m s | 0 | 0 | 0 | 0 | 0 |
| Scan resonance | Hz | 2117.91 | 2116.55 | 2120.32 | 2119.9 | 2124.94 |
| Piston mode | Hz | 5335.62 | 2695.26 | 2717.37 | 8277.98 | 9299.37 |
| Rest capacitance | pF | 2.0718 | 2.6243 | 4.1437 | 5.2991 | 4.1437 |
| Q in air | - | 137.706 | 80.9097 | 110.652 | 147.749 | 110.893 |
| Drive voltage, air | V | 76.5518 | 71.2559 | 62.4858 | 58.7931 | 62.5538 |
| Hinge shear stress | MPa | 213.494 | 206.98 | 161.005 | 214.485 | 284.811 |
| df/dw | %/um | 5.0561 | 2.7643 | 3.7147 | 5.6735 | 5.9609 |
| df/dt | %/um | 0.4517 | 1.8674 | 0.6225 | 0.1693 | 0.3771 |
| Sigma f | % | 0.846 | 0.556 | 0.6278 | 0.946 | 0.9955 |
| Cpk, 2000 to 2240 Hz | - | 2.1934 | 3.3014 | 2.9971 | 1.9929 | 1.8132 |
| Constants |   |   |   |   |   |   |
| E, silicon | GPa | 169 | &lt;110&gt; |   |   |   |
| G, silicon | GPa | 66.0156 |   |   |   |   |
| Poisson ratio | - | 0.28 |   |   |   |   |
| Run 1 correlation factor | - | 0.9931 | mean of measured / predicted over the four splits |   |   |   |
| Mirror amplitude, mechanical | deg | 10 | 40 deg optical / 4 |   |   |   |
| Width tolerance, 3 sigma | um | 0.5 | PG-12 table 2 |   |   |   |
| Thickness tolerance, 3 sigma | um | 0.5 | PG-12 table 2 |   |   |   |

**Sheet: Run1**

| Run 1 correlation, hinge width splits |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Same plate and comb on all splits, t = 50 um, L = 1270 um. J from layout extract. |   |   |   |   |   |   |
| J, kg m2 | 0 |   |   |   |   |   |
| Split, w drawn um | Die measured | Mean f measured Hz | f predicted Hz, no factor | Spread of split, % 1 sigma | Measured / predicted | Residual after factor % |
| 22 | 6 | 1848.5 | 1851.46 | 0.61 | 0.9984 | 0.538 |
| 26 | 5 | 2285.1 | 2296.3 | 0.42 | 0.9951 | 0.2078 |
| 30 | 6 | 2720 | 2742.26 | 0.62 | 0.9919 | -0.1185 |
| 34 | 6 | 3140.5 | 3182.41 | 0.2 | 0.9868 | -0.6272 |
| Mean factor |   |   |   |   | 0.9931 |   |
| All four splits land within 1 % after the factor. Happy to use this for MM4. SS |   |   |   |   |   |   |

## run1\_LDV\_results.csv

[Open the file](inputs/run1_LDV_results.csv) · CSV table, 1 KB

| die | wafer | hinge\_w\_drawn\_um | hinge\_L\_drawn\_um | f\_scan\_Hz | Q\_ringdown\_air | Vdrive\_for\_10deg\_mech\_V | note |
|---|---|---|---|---|---|---|---|
| R1-02-01 | 2 | 22 | 1270 | 1835.0 | 86.1 | 88.6 |   |
| R1-02-02 | 2 | 22 | 1270 | 1861.9 | 94.1 | 92.4 |   |
| R1-02-03 | 2 | 22 | 1270 | 1856.5 | 93.8 | 88.9 |   |
| R1-07-04 | 7 | 22 | 1270 | 1834.8 | 92.1 | 88.5 |   |
| R1-07-05 | 7 | 22 | 1270 | 1850.5 | 92.5 | 89.1 |   |
| R1-07-06 | 7 | 22 | 1270 | 1852.1 | 91.7 | 91.2 |   |
| R1-02-07 | 2 | 26 | 1270 | 2277.0 | 113.7 | 98.6 |   |
| R1-02-08 | 2 | 26 | 1270 | 2297.2 | 114.1 | 96.0 |   |
| R1-02-09 | 2 | 26 | 1270 |   |   |   | mirror stuck to handle, not tested |
| R1-07-10 | 7 | 26 | 1270 | 2275.9 | 115.9 | 103.1 |   |
| R1-07-11 | 7 | 26 | 1270 | 2282.1 | 112.8 | 102.4 |   |
| R1-07-12 | 7 | 26 | 1270 | 2293.4 | 111.8 | 102.6 |   |
| R1-02-13 | 2 | 30 | 1270 | 2730.8 | 136.7 | 109.3 |   |
| R1-02-14 | 2 | 30 | 1270 | 2718.3 | 130.0 | 107.1 |   |
| R1-02-15 | 2 | 30 | 1270 | 2704.4 | 132.8 | 112.6 |   |
| R1-07-16 | 7 | 30 | 1270 | 2737.7 | 133.6 | 108.8 |   |
| R1-07-17 | 7 | 30 | 1270 | 2733.1 | 140.7 | 105.7 |   |
| R1-07-18 | 7 | 30 | 1270 | 2696.0 | 136.1 | 110.1 |   |
| R1-02-19 | 2 | 34 | 1270 | 3134.2 | 151.9 | 116.7 |   |
| R1-02-20 | 2 | 34 | 1270 | 3143.2 | 154.1 |   | drive pad scratched, piezo shaker only |
| R1-02-21 | 2 | 34 | 1270 | 3144.6 | 158.9 | 116.3 |   |
| R1-07-22 | 7 | 34 | 1270 | 3131.0 | 156.7 | 121.0 |   |
| R1-07-23 | 7 | 34 | 1270 | 3145.7 | 152.6 | 118.9 |   |
| R1-07-24 | 7 | 34 | 1270 | 3144.4 | 160.8 | 112.0 |   |
