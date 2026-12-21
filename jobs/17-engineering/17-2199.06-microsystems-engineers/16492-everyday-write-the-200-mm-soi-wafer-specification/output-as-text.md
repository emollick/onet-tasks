# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MS-0147\_RevA.docx

[Open the file](output/MS-0147_RevA.docx) · Word document, 297 KB

**Wafer, SOI, 200 mm, 60 µm Device Layer, 2 µm Buried Oxide**

| Specification | MS-0147                     | Revision  | A            |
|---------------|-----------------------------|-----------|--------------|
| Part number   | 610-0147-01                 | ECO       | ECO-2026-014 |
| Used on       | SM4 sense die (200 mm line) | Effective |              |

| **Approval**        | **Name**        | **Signed / date** |
|---------------------|-----------------|-------------------|
| Sensor Design       | Tuan Bailey     |                   |
| Process Integration | Henry Zhou      |                   |
| Supplier Quality    | Victoria Fields |                   |
| Supply Chain        | Marisol Gray    |                   |
| Document Control    | Peggy George    |                   |

#### 1. Scope

This specification covers 200 mm bonded silicon-on-insulator (SOI) wafers used as starting material for Precita SM4 accelerometer sense die. It defines construction, limits, verification, marking, packaging and the records supplied with each lot.

#### 2. Applicable documents

The issue in effect on the date of the purchase order applies. Order of precedence: this specification, then the documents listed here. Where they disagree, this specification governs.

| **Document** | **Title**                                                                                                                       |
|--------------|---------------------------------------------------------------------------------------------------------------------------------|
| SEMI M1      | Specification for Polished Single Crystal Silicon Wafers                                                                        |
| SEMI T7      | Specification for Back Surface Marking of Double-Side Polished Wafers With a Two-Dimensional Matrix Code Symbol                 |
| SEMI MF26    | Test Methods for Determining the Orientation of a Semiconductive Single Crystal                                                 |
| SEMI MF42    | Test Methods for Conductivity Type of Extrinsic Semiconducting Materials                                                        |
| SEMI MF84    | Test Method for Measuring Resistivity of Silicon Wafers With an In-Line Four-Point Probe                                        |
| SEMI MF847   | Test Methods for Measuring Crystallographic Orientation of Flats on Single Crystal Silicon Wafers by X-Ray Techniques           |
| SEMI MF1152  | Test Method for Dimensions of Notches on Silicon Wafers                                                                         |
| SEMI MF1188  | Test Method for Interstitial Oxygen Content of Silicon by Infrared Absorption With Short Baseline                               |
| SEMI MF1390  | Test Method for Measuring Bow and Warp on Silicon Wafers by Automated Noncontact Scanning                                       |
| SEMI MF1530  | Test Method for Measuring Flatness, Thickness, and Total Thickness Variation on Silicon Wafers by Automated Noncontact Scanning |

#### 3. Definitions

| **Term**                     | **Meaning in this specification**                                                                                                                                                                                                                                                                    |
|------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Device side; back surface    | The device side is the surface of the bonded device layer. The back surface is the opposite surface, on the handle.                                                                                                                                                                                  |
| Fixed quality area (FQA)     | The area within 95.0 mm radius of the wafer center (nominal 5 mm edge exclusion on a 200 mm wafer). R10, R15, R16, R17, R19, R20, R21, R25 and R29 apply inside the FQA. All other requirements apply to the whole wafer unless the requirement says otherwise.                                      |
| Measurement sites            | Nine sites, numbered as in Figure 1. Site 1: center. Sites 2, 3, 4, 5: 47 mm radius at 0°, 90°, 180°, 270°. Sites 6, 7, 8, 9: 94 mm radius at 0°, 90°, 180°, 270°. The notch is 0°. Angles increase counterclockwise, viewed from the device side. The same positions are used for R10, R15 and R16. |
| Device layer thickness       | The thickness of the device silicon only. R15 applies to each individual site on each wafer, not to a wafer or lot average.                                                                                                                                                                          |
| Device layer thickness range | The largest minus the smallest of the nine site values on one wafer.                                                                                                                                                                                                                                 |
| Handle thickness             | The thickness of the handle silicon only at the wafer center, without oxide films.                                                                                                                                                                                                                   |
| Total thickness              | The thickness of the finished wafer at the center, including the handle, buried oxide, device layer and back surface oxide.                                                                                                                                                                          |
| Rotation                     | The angle in the wafer plane between the \<110\> direction of the device layer and the \<110\> direction of the handle to which the notch is referenced. Notch error (R3) is separate and is not part of R14.                                                                                        |
| Edge terrace                 | The ring, measured radially inward from the handle edge, that has no device layer.                                                                                                                                                                                                                   |
| Bow, warp                    | Measured on the finished wafer, back surface oxide in place, free-standing, device side up.                                                                                                                                                                                                          |
| Bond void                    | Any unbonded area at a bonded interface. Its size is its largest dimension.                                                                                                                                                                                                                          |
| Edge chip depth              | The distance a chip extends radially inward from the wafer edge.                                                                                                                                                                                                                                     |
| Lot                          | Wafers processed together through bonding and finishing under one supplier lot number.                                                                                                                                                                                                               |
| Final clean                  | The last wet clean before the wafers are sealed in the inner bag.                                                                                                                                                                                                                                    |
| Working day                  | Monday to Friday at the ship-to address, public holidays excluded.                                                                                                                                                                                                                                   |

#### 4. Requirements

##### 4.1 Construction

The wafer shall be fusion-bonded SOI. The buried oxide shall be thermal oxide, grown wet or dry at the supplier’s option, on the handle wafer before bonding. The thermal oxide grown on the back surface of the handle in the same step shall be kept on the finished wafer. The back surface shall carry no nitride, polysilicon or other film.

The bond shall be annealed at 1050 °C or higher for at least 2 hours. The device layer shall be ground and polished back from a bulk Czochralski wafer; epitaxial, implanted-cleave and SIMOX layers are not permitted. Both starting wafers shall be prime grade virgin silicon; reclaimed wafers are not permitted.

##### 4.2 Requirements table

\(C\) marks a critical characteristic. Critical characteristics shall be measured on every wafer and reported by wafer (section 8). Wafer counts are minimums for each lot.

| **No.** | **Characteristic**                                                 | **Limit**                                                                    | **Verification method**                                              | **Verification frequency**               |
|---------|--------------------------------------------------------------------|------------------------------------------------------------------------------|----------------------------------------------------------------------|------------------------------------------|
| R1      | Diameter                                                           | 200.0 ±0.2 mm                                                                | SEMI M1                                                              | Per lot, 2 wafers                        |
| R2      | Orientation feature                                                | One notch, in the handle; dimensions per SEMI M1 for 200 mm wafers. No flats | SEMI MF1152                                                          | Per lot, 2 wafers                        |
| R3      | Notch orientation, handle                                          | \<110\> ±1.0°                                                                | SEMI MF847                                                           | Per ingot                                |
| R4      | Edge profile                                                       | Rounded and polished, per SEMI M1                                            | SEMI M1                                                              | Per lot, 2 wafers                        |
| R5      | Handle type and dopant                                             | p-type, boron                                                                | SEMI MF42                                                            | Per ingot                                |
| R6      | Handle resistivity                                                 | 1 to 20 Ω·cm                                                                 | SEMI MF84                                                            | Per ingot                                |
| R7      | Handle orientation                                                 | \(100\) ±0.5°                                                                | SEMI MF26                                                            | Per ingot                                |
| R8      | Handle thickness, center                                           | 725 ±10 µm                                                                   | SEMI MF1530                                                          | Every wafer, before bond                 |
| R9      | Interstitial oxygen, both wafers                                   | 18 ppma maximum (IOC-88)                                                     | SEMI MF1188                                                          | Per ingot                                |
| R10 (C) | Buried oxide thickness, each site                                  | 2.00 ±0.10 µm                                                                | Ellipsometry or reflectometry, 9 sites                               | Every wafer, on handle before bond       |
| R11     | Device layer type and dopant                                       | p-type, boron                                                                | SEMI MF42                                                            | Per ingot                                |
| R12 (C) | Device layer resistivity                                           | 0.010 to 0.020 Ω·cm                                                          | SEMI MF84                                                            | Every wafer, on device wafer before bond |
| R13     | Device layer orientation                                           | \(100\) ±0.5°                                                                | SEMI MF26                                                            | Per ingot                                |
| R14     | Rotation, device layer to handle                                   | ±1.0°                                                                        | Supplier method                                                      | Per lot, 2 wafers                        |
| R15 (C) | Device layer thickness, each site                                  | 60.0 ±0.6 µm                                                                 | FTIR or IR interferometry, 9 sites                                   | Every wafer                              |
| R16 (C) | Device layer thickness range, within wafer                         | 1.0 µm maximum                                                               | Calculated from R15 data                                             | Every wafer                              |
| R17     | Device surface roughness                                           | 0.5 nm RMS maximum, 10 µm × 10 µm scan                                       | AFM                                                                  | Per lot, 1 wafer                         |
| R18     | Total thickness at center, finished wafer                          | 750 to 800 µm                                                                | SEMI MF1530                                                          | Every wafer                              |
| R19     | Total thickness variation, finished wafer                          | 6 µm maximum                                                                 | SEMI MF1530                                                          | Every wafer                              |
| R20     | Bow, finished wafer                                                | ±60 µm                                                                       | SEMI MF1390                                                          | Every wafer                              |
| R21     | Warp, finished wafer                                               | 80 µm maximum                                                                | SEMI MF1390                                                          | Every wafer                              |
| R22     | Edge terrace width                                                 | 1.5 to 3.0 mm                                                                | Optical                                                              | Per lot, 2 wafers                        |
| R23     | Back surface oxide thickness                                       | 2.2 µm maximum, thermal oxide kept                                           | Ellipsometry or reflectometry                                        | Per lot, 2 wafers                        |
| R24     | Back surface finish, handle silicon under the oxide                | Polished                                                                     | Visual                                                               | Every wafer                              |
| R25     | Bond voids                                                         | None 0.5 mm or larger                                                        | Scanning acoustic microscopy                                         | Every wafer                              |
| R26     | Edge chips                                                         | None over 0.25 mm radial depth                                               | Collimated bright light; measure any chip                            | Every wafer                              |
| R27     | Cracks                                                             | None, of any length                                                          | Collimated bright light                                              | Every wafer                              |
| R28     | Surface metals, device side, each of Na, K, Ca, Cr, Fe, Ni, Cu, Zn | 5 × 10¹⁰ atoms/cm² maximum                                                   | TXRF or VPD-ICP-MS; detection limit below the limit for each element | Per lot, 1 wafer                         |
| R29     | Particles, device side, 0.3 µm and larger                          | 30 per wafer maximum                                                         | Laser surface scan                                                   | Every wafer                              |
| R30     | Wafer ID mark                                                      | Data matrix per SEMI T7, back surface, 8 to 16 characters, no repeats        | Read through the back surface oxide                                  | Every wafer                              |

##### 4.3 Workmanship

Finished wafers shall have no slip, haze, stains or scratches on either surface when inspected by unaided eye under collimated bright light. The supplier shall inspect every wafer. Edge chips and cracks are covered by R26 and R27.

(picture: Plan view of the 200 mm wafer with notch, fixed quality area, nine measurement sites and back surface mark; section through the wafer edge showing device layer, buried oxide, handle, back surface oxide and edge terrace.)

**Figure 1. Plan view and edge section**

#### 5. Verification

The supplier shall inspect at the frequency in the requirements table. Characteristics inspected by sample are accepted on zero failures. After a failure, the supplier shall inspect every wafer in the lot for that characteristic. Wafers that do not meet a requirement shall not be shipped.

Acceptance is on the supplier’s inspection data supplied under section 8.

Wafers that do not meet this specification may be returned at the supplier’s expense within 60 days of receipt at the ship-to address.

The supplier shall not change starting material source, bond process, oxide process, polishing process or manufacturing site without written notice 90 days in advance and written acceptance from Precita.

#### 6. Marking

Location: each wafer shall carry one laser-scribed mark on the back surface, at the position given by SEMI T7, in the handle silicon (R30). The device side shall carry no mark.

Format: two-dimensional data matrix per SEMI T7. The mark shall read through the back surface oxide on the finished wafer.

Content: 8 to 16 characters, capital letters and digits only, in this order: the two-letter supplier code in section 9, the supplier lot number without punctuation, and the wafer number within the lot, two digits or more. IDs shall not repeat within or between lots.

#### 7. Packaging and shipment

Container: clean 200 mm cassette-type polypropylene shipping box with 25 slots, one supplier lot per box, with foam overpack. A box may be partly filled if it is filled from slot 1 without gaps.

Orientation: slot 1 is at the H-bar end. The lowest wafer number in the box shall be in slot 1 and the others shall follow in ascending order. The device side of every wafer shall face away from the H-bar. All notches shall be down.

Bagging: double bag. The inner bag shall be polyethylene, purged with dry nitrogen and sealed. The outer bag shall be sealed moisture-barrier foil. A desiccant and a humidity card shall be placed between the bags.

Label: one label on the outside of the box and one on the outside of the outer bag. Each label shall show:

- Precita Instruments, Inc.

- Precita part number and revision: 610-0147-01 Rev A

- Purchase order number

- Supplier lot number

- Quantity

- Wafer ID range

- Date of final clean

Shelf life: 12 months from the date of final clean. Wafers shall arrive with at least 9 months of shelf life remaining.

Ship to: Cedar Mill Microfab, Materials Receiving, Dock 3, 2210 NW Rockrose Way, Hillsboro, OR 97124. Receiving hours are 07:00 to 15:00, Monday to Friday.

#### 8. Records

The supplier shall send the certificate and the data file to sqa@precitainstruments.com and materials@cedarmillmicrofab.com at least 2 working days before the wafers arrive.

Certificate: one certificate of conformance per lot, stating part number, specification number and revision, purchase order, supplier lot, quantity, wafer ID range and date of final clean. It shall give the measured results for characteristics verified per ingot or by sample, including surface metals for each element (R28), and shall confirm that every wafer meets R24, R26, R27, R30 and section 4.3.

Data file: one file per lot in CSV format, one row per wafer, with the columns below in this order. Values shall be measured values for that wafer, not lot averages. Values measured before bonding shall be reported against the finished wafer ID.

| **Column** | **Content**                                               | **Unit** | **Requirement** |
|------------|-----------------------------------------------------------|----------|-----------------|
| 1          | Wafer ID                                                  |          | R30             |
| 2          | Total thickness at center                                 | µm       | R18             |
| 3          | Total thickness variation                                 | µm       | R19             |
| 4          | Bow, with sign                                            | µm       | R20             |
| 5          | Warp                                                      | µm       | R21             |
| 6          | Particle count, device side, 0.3 µm and larger            | count    | R29             |
| 7 to 15    | Device layer thickness, sites 1 to 9, one column per site | µm       | R15             |
| 16         | Device layer thickness range                              | µm       | R16             |
| 17 to 25   | Buried oxide thickness, sites 1 to 9, one column per site | µm       | R10             |
| 26         | Device layer resistivity                                  | Ω·cm     | R12             |
| 27         | Handle thickness, center                                  | µm       | R8              |
| 28         | Bond voids 0.5 mm or larger                               | count    | R25             |

Retention: the supplier shall keep inspection records for 7 years.

Material declarations: material shall meet current RoHS and REACH restrictions. A statement on the certificate is sufficient.

#### 9. Approved sources

| **Supplier**            | **Place**     | **Supplier part number** | **Supplier code for wafer ID** |
|-------------------------|---------------|--------------------------|--------------------------------|
| Laurentide Silicon Inc. | Bromont, QC   | LSB-200-060-020-725      | LS                             |
| Hokuei Wafer Co., Ltd.  | Toyama, Japan | HB8-60/2.0-725           | HW                             |

These are base part numbers. The purchase order gives the complete supplier part number. All wafers supplied shall meet this specification, whichever supplier part number is ordered.

#### 10. Revision history

| **Rev** | **Date** | **ECO**      | **Description**                              | **By**     |
|---------|----------|--------------|----------------------------------------------|------------|
| A       |          | ECO-2026-014 | Initial release. Derived from MS-0112 Rev C. | B. Johnson |

## MS-0147\_RevA\_Basis.xlsx

[Open the file](output/MS-0147_RevA_Basis.xlsx) · Excel workbook, 16 KB

**Sheet: Basis**

| PRECITA INSTRUMENTS, INC. |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Form DOC-003-F1  Basis sheet for material specification |   |   |   |   |   |   |   |   |
| Internal. Filed with the ECO. Not for release to suppliers. |   |   |   |   |   |   |   |   |
| Specification / Rev |   | MS-0147 Rev A |   | ECO |   | ECO-2026-014 |   |   |
| Part number |   | 610-0147-01 |   | Parent specification / Rev |   | MS-0112 Rev C |   |   |
| Prepared by |   | B. Johnson |   | Date |   | 12 Feb 2026 |   |   |
| Req. no. | Characteristic | Limit in this spec | Need that sets it | Source document and section | Calculation, if any | Limit in parent spec | Source 1: Laurentide Silicon Inc.<br>standard product meets? If not, option needed | Source 2: Hokuei Wafer Co., Ltd.<br>standard product meets? If not, option needed |
| R1 | Diameter | 200.0 ±0.2 mm | Line tooling. | CMF-SM-200 Rev 7 §2 | n/a | Item 1: 150.0 ±0.2 mm | Yes. 200.0 ±0.2 mm | Yes. 200.0 ±0.2 mm |
| R2 | Orientation feature | One notch, in the handle; dimensions per SEMI M1 for 200 mm wafers. No flats | Line takes a notch in the handle. Replaces the primary flat. | CMF-SM-200 Rev 7 §2 | n/a | Items 2 and 4: primary flat 57.5 ±2.5 mm, no secondary flat | Yes. Notch, SEMI M1 | Yes. Notch, SEMI M1 |
| R3 | Notch orientation, handle | &lt;110&gt; ±1.0° | Springs within 2.0° of &lt;110&gt; in the device layer, worst case. Notch error and bond rotation both count. | EM-0461 §4 | R3 + R14 = 1.0° + 1.0° = 2.0°, limit 2.0°. No margin. Lithography alignment (better than 0.1°) ignored, as the memo directs. | Item 3: primary flat &lt;110&gt; ±1° | Yes. ±1° | Yes. ±1° |
| R4 | Edge profile | Rounded and polished, per SEMI M1 | Line handling. Edge-grip robots. | CMF-SM-200 Rev 7 §2 and §3 | n/a | Section 3.3: rounded and polished, SEMI M1 | Not asked in RFI-2026-003. Meets the same wording on the 150 mm part. Confirm in quote | Not asked in RFI-2026-003. Confirm in quote |
| R5 | Handle type and dopant | p-type, boron | Front-side substrate contact SUBC-1 needs a p-type boron handle. The handle is grounded on SM4; it floated on SM3. | EM-0461 §5; CMF-SM-200 Rev 7 §5 | n/a | Item 5: any | Yes. p-type B | Yes. p-type B |
| R6 | Handle resistivity | 1 to 20 Ω·cm | Upper limit: SUBC-1 needs 20 Ω·cm or lower. Lower limit: back-to-front alignment looks through the handle in infrared; keep the 1 Ω·cm floor. | EM-0461 §5; CMF-SM-200 Rev 7 §5 | n/a | Item 6: 1 Ω·cm minimum, no upper limit | Yes. 1 to 20 Ω·cm | NO. Standard is 1 to 30 Ω·cm. Option -R20: ingot selected to 1 to 20 Ω·cm. No charge, must be on the order |
| R7 | Handle orientation | (100) ±0.5° | Both wafers (100) as before. | EM-0461 §4; DOC-003 Rev F 5.4 | n/a | Item 7: (100) ±0.5° | Yes. (100) ±0.5° | Yes. (100) ±0.5° |
| R8 | Handle thickness, center | 725 ±10 µm | Total thickness at center 750 to 800 µm with every layer at worst case (R18). The die itself has no need here. | EM-0461 §7; CMF-SM-200 Rev 7 §2; DOC-003 Rev F 5.2 | Max: 800 − 60.6 − 2.10 − 2.20 = 735.1 µm. Min: 750 − 59.4 − 1.90 − 0 = 688.7 µm. Nominal kept at 725, the list product of both sources. Loosest round tolerance on 725 is ±10: 735 + 60.6 + 2.10 + 2.20 = 799.9 ≤ 800. ±15 gives 804.9 and fails. | Item 8: 625 ±15 µm | Yes. 725 ±10 µm | NO. Standard is 725 ±15 µm; its stack reaches 740 + 60.5 + 2.08 + 2.08 = 804.7 µm. Option -T10: 725 ±10 µm, +4 % |
| R9 | Interstitial oxygen, both wafers | 18 ppma maximum (IOC-88) | No new need stated. Carried over. Note: MF1188 is an infrared method and does not read well in silicon as heavily doped as the device wafer. Ask sources how they certify it. | DOC-003 Rev F 5.4 | n/a | Item 9: 18 ppma maximum (IOC-88) | Yes. ≤ 16 ppma. RFI answer does not say which wafer | Yes. ≤ 17 ppma. RFI answer does not say which wafer |
| R10 (C) | Buried oxide thickness, each site | 2.00 ±0.10 µm | Lower limit: anchor-to-handle capacitance 7.65 pF maximum on 0.42 mm². Upper limit: vapor HF release VHF-2 qualified to 2.10 µm. Critical. By wafer, nine sites, on the handle before bond. | EM-0461 §3 and §8; CMF-SM-200 Rev 7 §5; NCR log notes tab, note 3 | t min = ε0 × 3.9 × A / C = 8.854E-12 × 3.9 × 0.42E-6 / 7.65E-12 = 1.896 µm, rounded up to 1.90. At 1.90 µm C = 7.63 pF. Window 1.90 to 2.10 = 2.00 ±0.10. Parent low limit of 1.8 µm would give 8.06 pF. | Item 10: 2.0 ±0.2 µm, 2 wafers per lot | Yes, exactly at the limit. 2.0 µm ±5 % = 1.90 to 2.10 µm. Nine-site by-wafer data not asked in RFI; confirm | Yes. 2.0 ±0.08 µm. Nine-site by-wafer data not asked in RFI; confirm |
| R11 | Device layer type and dopant | p-type, boron | p-type boron, unchanged. | EM-0461 §5 | n/a | Item 11: p-type, boron | Yes. p-type B | Yes. p-type B |
| R12 (C) | Device layer resistivity | 0.010 to 0.020 Ω·cm | Unchanged range. Critical, so every wafer. May be taken on the device wafer before bond. | EM-0461 §5 and §8; DOC-003 Rev F 4.3 | n/a | Item 12: 0.010 to 0.020 Ω·cm, per ingot | Yes. 10 to 20 mΩ·cm. By-wafer data not asked in RFI; confirm | Yes. 0.010 to 0.020 Ω·cm. By-wafer data not asked in RFI; confirm |
| R13 | Device layer orientation | (100) ±0.5° | Both wafers (100) as before. | EM-0461 §4; DOC-003 Rev F 5.4 | n/a | Item 13: (100) ±0.5° | Yes. (100) ±0.5° | Yes. (100) ±0.5° |
| R14 | Rotation, device layer to handle | ±1.0° | As R3. Defined between the two crystal directions, so that the notch error is not counted inside it. | EM-0461 §4 | 2.0° − 1.0° (R3) = 1.0° | Item 14: ±1.0° | Yes, exactly at the limit. ±1.0°. The ±0.3° option is not needed | Yes. ±0.5° |
| R15 (C) | Device layer thickness, each site | 60.0 ±0.6 µm | ±1.0 % of scale factor allocated to device layer thickness, every site on every wafer. Critical. Nine sites. | EM-0461 §1, §6 and §8 | Scale factor is proportional to thickness. 60 µm × 1.0 % = ±0.6 µm | Item 15: 60 ±1.0 µm | Limit yes: 60 ±0.5 µm. Data NO: standard is 5 sites per wafer. Option -9S: nine sites, our positions. No charge, must be on the order | Yes. 60 ±0.5 µm, nine sites, our positions, CSV |
| R16 (C) | Device layer thickness range, within wafer | 1.0 µm maximum | Landing step tolerates 15 s between first and last site to reach buried oxide. Critical. Etch lag excluded by Cedar Mill. | EM-0461 §2 and §8; CMF-SM-200 Rev 7 §4 | 4.0 µm/min × 15 s / 60 = 1.0 µm. Not covered by R15, which alone would allow 1.2 µm | Item 16: 2.0 µm maximum | Yes. ≤ 0.8 µm. Nine-site basis needs -9S, see R15 | Yes, exactly at the limit. ≤ 1.0 µm |
| R17 | Device surface roughness | 0.5 nm RMS maximum, 10 µm × 10 µm scan | No new need stated. Carried over. | DOC-003 Rev F 5.4 | n/a | Item 17: 0.5 nm RMS maximum | Yes. ≤ 0.3 nm RMS | Yes. ≤ 0.3 nm RMS |
| R18 | Total thickness at center, finished wafer | 750 to 800 µm | Line acceptance limit, all layers and films included. By-wafer value required in the line’s data file. | CMF-SM-200 Rev 7 §2 and §7 | Worst case from R8, R10, R15, R23: min 715 + 59.4 + 1.90 + 0 = 776.3 µm; max 735 + 60.6 + 2.10 + 2.20 = 799.9 µm | None | Yes. 715 + 59.5 + 1.90 + 1.90 = 778.3 to 735 + 60.5 + 2.10 + 2.10 = 799.7 µm | NO with standard handle: up to 804.7 µm. Yes with -T10 (R8): 778.3 to 799.7 µm |
| R19 | Total thickness variation, finished wafer | 6 µm maximum | Line acceptance limit. By-wafer value required. Read inside the FQA; otherwise the terrace step would count. | CMF-SM-200 Rev 7 §2 and §7 | n/a | Item 18: 8 µm maximum | Yes. ≤ 5 µm | Yes. ≤ 5 µm |
| R20 | Bow, finished wafer | ±60 µm | Line acceptance limit, absolute value. By-wafer value required. | CMF-SM-200 Rev 7 §2, §3 and §7 | n/a | Item 19: ±120 µm, 5 wafers per lot | Yes with back oxide kept: ≤ 40 µm. Stripped is up to 160 µm and fails | Yes with back oxide kept: ≤ 50 µm. Stripped is typically 140 µm and fails |
| R21 | Warp, finished wafer | 80 µm maximum | Line acceptance limit. By-wafer value required. | CMF-SM-200 Rev 7 §2 and §7 | n/a | Item 20: 130 µm maximum, 5 wafers per lot | Yes with back oxide kept: ≤ 60 µm | Yes with back oxide kept: ≤ 60 µm |
| R22 | Edge terrace width | 1.5 to 3.0 mm | Lower limit: robots touch the outer 1.5 mm, no device layer there. Upper limit: exposed oxide inside the etch clamp seal. | CMF-SM-200 Rev 7 §2 and §3 | n/a | Item 21: 3.0 mm maximum, no lower limit | Yes. 2.0 ±0.5 mm = 1.5 to 2.5 mm | Yes. 1.5 to 3.0 mm |
| R23 | Back surface oxide thickness | 2.2 µm maximum, thermal oxide kept | Line accepts thermal oxide to 2.2 µm. Oxide has to be kept to hold R20. The parent called for it to be stripped. | CMF-SM-200 Rev 7 §2 and §3; EM-0461 §7 | Grown with the buried oxide, so 1.90 to 2.10 µm expected, inside 2.2. No minimum set: bow (R20) is the control. | Item 22: oxide stripped | Yes. Kept or stripped, same price. State “back oxide kept” on the order | Yes. Kept or stripped, same price. State “back oxide kept” on the order |
| R24 | Back surface finish, handle silicon under the oxide | Polished | Infrared back-to-front alignment needs a polished back. | EM-0461 §7 | n/a | Item 22: polished | Yes. Polished | Yes. Polished |
| R25 | Bond voids | None 0.5 mm or larger | Line acceptance limit. NCR 23-058 asked for a size limit and scanning acoustic inspection of every wafer. | CMF-SM-200 Rev 7 §2; NCR log 23-058 | n/a | Item 23: no visible voids, IR | Yes. None ≥ 0.5 mm, acoustic, every wafer | Yes. None ≥ 0.3 mm, acoustic, every wafer |
| R26 | Edge chips | None over 0.25 mm radial depth | NCR 23-102: no chip limit in the parent. | NCR log 23-102 | n/a | None (NCR 23-102) | Yes. None &gt; 0.2 mm | Yes. None &gt; 0.25 mm |
| R27 | Cracks | None, of any length | NCR 23-102: no cracks of any length. | NCR log 23-102 | n/a | Section 3.3: free of cracks | Not asked in RFI-2026-003. Meets the same wording on the 150 mm part. Confirm in quote | Not asked in RFI-2026-003. Confirm in quote |
| R28 | Surface metals, device side, each of Na, K, Ca, Cr, Fe, Ni, Cu, Zn | 5 × 10¹⁰ atoms/cm² maximum | Line acceptance limit; Ca added to the list. Reported once per lot. | CMF-SM-200 Rev 7 §2 and §7 | n/a | Item 24: 1 × 10¹¹ atoms/cm², without Ca, per quarter | Yes. ≤ 5E10, same eight elements. Per-lot frequency not asked in RFI; confirm | Yes. ≤ 1E10, same eight elements. Per-lot frequency not asked in RFI; confirm |
| R29 | Particles, device side, 0.3 µm and larger | 30 per wafer maximum | Line acceptance limit. By-wafer count required. | CMF-SM-200 Rev 7 §2 and §7 | n/a | Item 25: 50 per wafer, 0.5 µm and larger | Yes. ≤ 30. The ≤ 15 option is not needed | Yes. ≤ 20 |
| R30 | Wafer ID mark | Data matrix per SEMI T7, back surface, 8 to 16 characters, no repeats | Line tracks by back surface data matrix, 8 to 16 characters, unique. Device-side marks not allowed. NCR 24-063: keep the no-repeat rule. | CMF-SM-200 Rev 7 §6; NCR log 24-063 | Example: LS + lot L1-5066 + wafer 01 = LSL1506601, 10 characters | Section 5: SEMI M12, device side | NO. Standard is front alphanumeric, SEMI M12. Option -DM: back surface data matrix, SEMI T7, US\$650 setup | Yes. Back surface data matrix, SEMI T7 |
| (C) = critical characteristic. Shaded = standard product does not meet the requirement; option needed. Supplier values are from RFI-2026-003, Capability tab. FQA and site positions: EM-0461 §6. 95 mm radius is the 5 mm edge exclusion both sources list as standard. |   |   |   |   |   |   |   |   |

**Sheet: RFQ options**

| Options for the RFQ, by source |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| MS-0147 Rev A, ECO-2026-014. Internal. Not for release to suppliers. |   |   |   |   |   |   |
| Lines needed |   |   |   |   |   |   |
| Source | Requirement | Our limit | Source standard product | Option to order | Charge | What sets the limit |
| Laurentide | R30 Wafer ID mark | Back surface data matrix, SEMI T7 | Front alphanumeric, SEMI M12 | -DM | US\$650 setup | Cedar Mill tracks wafers by back surface mark. Device-side marks not allowed |
| Laurentide | R15, R16 Device layer thickness and range | Nine sites per wafer, positions in the spec | 5 sites per wafer | -9S | None. Must be on the order | Sensor Design asked for nine sites |
| Hokuei | R8 Handle thickness (and R18 total thickness) | 725 ±10 µm; total 750 to 800 µm | 725 ±15 µm; total up to 804.7 µm | -T10 | +4 % | Cedar Mill 800 µm maximum total thickness |
| Hokuei | R6 Handle resistivity | 1 to 20 Ω·cm | 1 to 30 Ω·cm | -R20 | None. Must be on the order | Cedar Mill substrate contact, 20 Ω·cm or lower |
| Both | R23 Back surface oxide | Kept | Kept or stripped | State “back oxide kept” | None | Cedar Mill 60 µm bow limit. Stripped wafers exceed it |
| Not asked in RFI-2026-003. Ask both sources to confirm in the quote |   |   |   |   |   |   |
| Requirement | Item | What to confirm |   |   |   |   |
| R4, R27 | Edge profile; cracks | Meets the requirement |   |   |   |   |
| R10 | Buried oxide data | Nine sites on every wafer, measured on the handle before bond, reported by finished wafer ID |   |   |   |   |
| R12 | Device layer resistivity data | Every wafer, measured before bond |   |   |   |   |
| R8, R18, R20, R21 | Handle thickness, total thickness, bow and warp data | Every wafer, in the data file |   |   |   |   |
| R28 | Surface metals | Measured every lot, eight elements |   |   |   |   |
| R9 | Interstitial oxygen | How it is certified on the heavily doped device wafer |   |   |   |   |
| Section 6 | Wafer ID content | Supplier code, lot number, wafer number; 8 to 16 characters |   |   |   |   |
| Budgetary cost at 75 wafers (RFI-2026-003, not valid for ordering). Total = wafers × price × (1 + adder) + setup |   |   |   |   |   |   |
| Source | Wafers | Standard price, US\$ each | Option adder, % | Setup, US\$ | Total, US\$ | US\$ per wafer |
| Laurentide | 75 | 395 | 0 | 650 | 30275 | 403.667 |
| Hokuei | 75 | 362 | 0.04 | 0 | 28236 | 376.48 |

**Sheet: Trace**

| Open actions, notes and parent items: where each one went |   |   |   |
|---|---|---|---|
| MS-0147 Rev A, ECO-2026-014. Internal. Not for release to suppliers. |   |   |   |
| NCR log MS-0112, entries with a spec action |   |   |   |
| NCR | Action asked for | Where it is in MS-0147 | Status |
| 23-058 | Void size limit and an inspection method that resolves it; scanning acoustic, every wafer | R25 | Closed by this spec |
| 23-077 | Thickness data by wafer and by site, in a file, not lot averages | R15, R16; section 8, data file columns 7 to 16 | Closed by this spec |
| 23-102 | Edge chips: none over 0.25 mm radial depth. No cracks of any length | R26, R27 | Closed by this spec |
| 24-009 | See packing in next issue (bag seal open) | Section 7, double sealed bag, desiccant, humidity card | Closed by this spec |
| 24-026 | State device side direction and slot order in the box | Section 7, Orientation | Closed by this spec |
| 24-063 | Already in Rev C. Keep (no repeat wafer IDs) | R30; section 6, Content | Kept |
| 25-012 | Date of final clean on label. Shelf life stated | Section 7, Label and Shelf life | Closed by this spec |
| V. Fields notes for MS-0147, 09 Feb 2026 |   |   |   |
| Note | Content | Where it is in MS-0147 | Status |
| 1 | Acceptance on supplier data; remove our receiving inspection and Z1.4 | Section 5. Z1.4 not in section 2 | Done |
| 2 | Certificate and data file to sqa@ 2 working days before arrival; one file for both | Section 8. Sent to Precita and Cedar Mill. Certificate also goes to Cedar Mill because it carries the per-lot surface metals | Done |
| 3 | Buried oxide by wafer, on handle before bond, same nine sites | R10 | Done |
| 4 | 60-day returns from receipt at Cedar Mill; 90-day change notice; 7-year records | Sections 5 and 8 | Done |
| 5 | Carry over Rev C sampling unless Tuan or Cedar Mill need every wafer | Raised to every wafer: R10, R12 (Sensor Design), R20, R21 (Cedar Mill). Raised to every lot: R28 (Cedar Mill). All others as Rev C | Done |
| Parent content not carried over |   |   |   |
| Parent item | Rev C content | Disposition | Reason |
| Items 2, 4; SEMI MF671 | Primary flat length; no secondary flat | Replaced by R2 | 200 mm wafer has a notch |
| Section 5; SEMI M12 | Front alphanumeric ID | Replaced by R30 | CMF-SM-200 §6 |
| Section 4; ANSI/ASQ Z1.4 | Receiving inspection at San Francisco | Removed | Note 1 |
| Section 6 | Single polyethylene bag, ship to San Francisco | Replaced; foam overpack carried over | CMF-SM-200 §7 |
| Section 8 | Caldera Silicon Corp. | Not listed | Declined 16 Jan 2026, no 200 mm bonding line |
| Assumptions to confirm at review |   |   |   |
| Where | What was assumed | Why | Who should confirm |
| Section 9; section 6 | Supplier codes LS and HW at the start of the wafer ID | Keeps IDs unique across the two sources. LS is used in MS-0112; HW is new | V. Fields |
| Section 3 | Site angles run counterclockwise from the notch, viewed from the device side | EM-0461 gives angles but not the direction | T. Bailey |
| Section 2 | Titles of SEMI T7 and SEMI MF1152, not in Rev C | Entered without access to the SEMI catalog | P. George |
| Section 3 | Thickness variation, bow and warp read inside the FQA | Rev C and CMF-SM-200 do not say. The terrace step would otherwise count in R19 | H. Zhou, with Cedar Mill |
| R4, R26, R27, section 4.3 | Edge profile 2 wafers per lot; chips, cracks and surface condition every wafer | Rev C gives no frequency for these | V. Fields |
| Section 8 | Certificate as well as data file goes to Cedar Mill | Their per-lot surface metals requirement | V. Fields |
