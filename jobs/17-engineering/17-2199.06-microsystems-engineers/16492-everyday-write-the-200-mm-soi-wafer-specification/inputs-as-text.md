# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CMF-SM-200\_Rev7\_Starting\_Material.pdf

[Open the file](inputs/CMF-SM-200_Rev7_Starting_Material.pdf) · PDF, 39 KB

```
--- page 1 of 2 ---
Starting Material Requirements
200 mm MEMS Line
Document CMF-SM-200, Revision 7, issued 12 December 2025
Cedar Mill Microfab, 2210 NW Rockrose Way, Hillsboro, OR 97124
Customer engineering contact: Duane Stephens, duane.stephens@cedarmillmicrofab.com
1. Use of this document
Customer-supplied wafers must meet this document before they enter the line. Limits here protect our tools
and other customers’ material. They do not replace the customer’s own product requirements. Wafers outside
these limits are placed on hold and the customer is contacted.
2. Wafer acceptance limits
Characteristic
Bulk silicon
Bonded SOI
Fused silica
Diameter
200.0 ±0.2 mm
200.0 ±0.2 mm
200.0 ±0.2 mm
Orientation feature
Notch, SEMI M1
Notch in handle, SEMI M1
Notch, SEMI M1
dimensions
Total thickness at center, all layers and
films included
700 to 775 µm
750 to 800 µm
700 to 750 µm
Total thickness variation
6 µm max
6 µm max
10 µm max
Bow, absolute value
40 µm max
60 µm max
60 µm max
Warp
60 µm max
80 µm max
80 µm max
Edge profile
Rounded, polished, SEMI
M1
Rounded, polished, SEMI
M1
Rounded, ground
Edge terrace width
n/a
1.5 to 3.0 mm
n/a
Back surface films
Bare, or thermal oxide to
2.2 µm
Bare, or thermal oxide to
2.2 µm
Poly required, see
section 8
Edge exclusion for particles and voids
5 mm
5 mm
5 mm
Particles, process side, 0.3 µm and larger
30 per wafer max
30 per wafer max
60 per wafer max
Bond voids
n/a
None 0.5 mm or larger
n/a
Surface metals, each of Na, K, Ca, Cr, Fe,
Ni, Cu, Zn
5 × 1010 atoms/cm² max
5 × 1010 atoms/cm² max
1 × 1011 atoms/cm²
max
3. Handling
Etch, release and sputter tools use electrostatic chucks and edge-grip robots. The robots touch the outer 1.5
mm of the process side. There must be no device layer in this band. A terrace wider than 3.0 mm leaves exposed
oxide inside the etch clamp seal.
Bow is measured free-standing with the process side up. SOI with a thick buried oxide usually needs a matching
thermal oxide on the back surface to stay inside the bow limit. Nitride and polysilicon back films are not
accepted on SOI. We do not remove back surface oxide before the first etch.
CEDAR MILL MICROFAB
CMF-SM-200  Rev 7
Released to customers under NDA.
Page 1 of 2

--- page 2 of 2 ---
4. Deep silicon etch, SOI
For device layers from 40 to 80 µm the process of record is DSE-60S. The etch rate over the last 10 µm is 4.0
µm/min. The low-frequency landing step tolerates up to 15 s between the first and the last site to reach buried
oxide. Beyond that, undercut at the oxide interface is not controlled. Pattern-related etch lag is handled in the
recipe and is not counted in the 15 s.
5. Release and substrate contact
Vapor HF release VHF-2 is qualified for buried oxide from 1.0 to 2.10 µm. Thicker oxide needs a
customer-funded release split.
Front-side substrate contact module SUBC-1 (etch to handle, aluminum contact) needs a p-type boron-doped
handle of 20 Ω·cm or lower. N-type handles form a junction at the contact and are not supported.
6. Wafer marking
Wafers are tracked by SEMI T7 data matrix on the back surface, read at each tool. The mark is in the handle
silicon and must read through any back surface oxide. Device-side marks are lost in processing and may not be
used on 200 mm material. Wafer IDs must be unique, 8 to 16 characters.
7. Packing, shipping and data
Cassette-type 200 mm shipping boxes with 25 slots, polypropylene. Wafer 1 goes in slot 1 at the H-bar end,
process side facing away from the H-bar. All notches down. One supplier lot per box; partly filled boxes are
accepted if filled from slot 1 without gaps.
Double bag: inner bag polyethylene, purged with dry nitrogen and sealed; outer bag moisture-barrier foil with
desiccant and a humidity card between the bags.
The outside of the box and of the outer bag carries a label with customer name, customer part number and
revision, purchase order, wafer supplier lot, quantity, wafer ID range, and date of final clean. Wafers start within
12 months of final clean. They must arrive with at least 9 months of this remaining.
The wafer supplier sends a data file in CSV format to materials@cedarmillmicrofab.com at least 2 working days
before the wafers arrive, one row per wafer: wafer ID, total thickness at center, TTV, bow, warp, particle count.
These are required for every wafer. Surface metals are reported once per lot.
Deliver to: Cedar Mill Microfab, Materials Receiving, Dock 3, 2210 NW Rockrose Way, Hillsboro, OR 97124.
Receiving hours 07:00 to 15:00, Monday to Friday. On arrival we check count, wafer IDs and box condition. We
do not measure incoming wafers.
8. Fused silica
Fused silica needs a polysilicon or metal back film for wafer sensing and chucking. Contact customer engineering
for the current film stack before ordering.
9. Changes in this revision
Rev
Date
Change
5
Mar 2024
Added SOI column for DSE-60S.
6
Feb 2025
Surface metals for silicon reduced from 1 × 1011. Ca added.
7
Dec 2025
Back surface data matrix replaces front alphanumeric mark. Back oxide limit raised from 2.0 to 2.2
µm. SUBC-1 added.
CEDAR MILL MICROFAB
CMF-SM-200  Rev 7
Released to customers under NDA.
Page 2 of 2
```

## DOC-003-F1\_Basis\_sheet\_blank.xlsx

[Open the file](inputs/DOC-003-F1_Basis_sheet_blank.xlsx) · Excel workbook, 7 KB

**Sheet: Basis**

| PRECITA INSTRUMENTS, INC. |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Form DOC-003-F1  Basis sheet for material specification |   |   |   |   |   |   |   |   |
| Internal. Filed with the ECO. Not for release to suppliers. |   |   |   |   |   |   |   |   |
| Specification / Rev |   |   |   | ECO |   |   |   |   |
| Part number |   |   |   | Parent specification / Rev |   |   |   |   |
| Prepared by |   |   |   | Date |   |   |   |   |
| Req. no. | Characteristic | Limit in this spec | Need that sets it | Source document and section | Calculation, if any | Limit in parent spec | Source 1: \_\_\_\_\_\_\_\_<br>standard product meets? If not, option needed | Source 2: \_\_\_\_\_\_\_\_<br>standard product meets? If not, option needed |

## DOC-003\_RevF\_Material\_Specifications.pdf

[Open the file](inputs/DOC-003_RevF_Material_Specifications.pdf) · PDF, 44 KB

```
--- page 1 of 2 ---
DOC-003 Material Specifications: Format and Content
Document
Revision
Effective
Owner
DOC-003
F
03 Nov 2025
Document Control, P. George
1. Purpose
This procedure sets the format of every material specification (MS series) that Precita releases to a supplier.
Specifications released before Rev F keep their old format until they are next revised.
2. Identification
2.1 Document Control assigns the MS number, the part number (610-xxxx-nn) and the ECO number. A wafer,
sheet or fluid that cannot be used in place of the old one gets its own part number and its own specification at
Rev A.
2.2 File name: MS-nnnn_RevX.docx. The basis sheet is MS-nnnn_RevX_Basis.xlsx.
2.3 The header of every page shows Precita Instruments, Inc., “Material Specification”, the MS number and the
revision. The footer shows “Page x of y” and the proprietary notice: “Uncontrolled when printed. Precita
Instruments proprietary; furnished for quotation and supply only.”
2.4 The first page carries the title, a block with MS number, revision, part number, ECO number, “used on” and
effective date, and an approval block. The title reads noun first: “Wafer, SOI, ...”. Approvers for wafers are
Sensor Design, Process Integration, Supplier Quality, Supply Chain and Document Control. The author leaves
signatures and effective date blank.
3. Sections
No.
Section
Content
1
Scope
What the material is and what it is used for, in general terms.
2
Applicable documents
Only standards that the text or tables call out. Number and title. State the order of
precedence.
3
Definitions
Terms the supplier could read two ways, including the quality area and measurement
sites.
4
Requirements
4.1 Construction. 4.2 Requirements table. 4.3 Workmanship. Figure 1.
5
Verification
Who inspects, sampling and acceptance, rejection, change notice.
6
Marking
Location, format, content.
7
Packaging and shipment
Container, orientation in the container, bagging, label content, ship-to address, shelf life.
8
Records
Certificate content, data files, retention, material declarations.
9
Approved sources
Supplier name, place and supplier part number.
10
Revision history
Revision, date, ECO, description, author. Rev A of a specification derived from another
names the parent.
4. Requirements table
4.1 Columns are: requirement number, characteristic, limit, verification method, verification frequency.
Requirements are numbered R1, R2, R3 and so on, without gaps. The text refers to a requirement by its
number.
4.2 Every limit has a number, a unit and a tolerance, minimum or maximum. “Good”, “visible”, “typical” and
similar words are not limits.
PRECITA INSTRUMENTS, INC.
DOC-003  Rev F
Uncontrolled when printed. Internal use.
Page 1 of 2

--- page 2 of 2 ---
4.3 Mark critical characteristics (C) after the requirement number. Sensor Design and Process Integration name
them. A critical characteristic is measured on every wafer and reported by wafer.
4.4 Use “shall” for what the supplier must do. SI units. SEMI test methods where one exists.
4.5 Figure 1 shows the plan view with orientation feature, quality area and mark location, and a section through
the edge with the layer stack. Dimensions in the figure match the table.
5. Setting limits
5.1 Limits come from what the part and the process lines need. Use the loosest round value that satisfies every
need, so that we do not pay for precision we cannot use. A supplier’s better standard capability is not a reason
to tighten a limit.
5.2 Where two needs apply to one characteristic, both must be met with all tolerances at their worst case.
5.3 Check each limit against the standard product of each approved source. Where a source needs an option or
a selection to meet it, keep the limit and note the option on the basis sheet.
5.4 Where no new need has been stated for a characteristic, carry over the limit from the parent specification.
6. What stays out of a specification
Specifications leave the building. Design rationale, die dimensions and architecture, electrical budgets, process
recipes, prices, customer names and one supplier’s capability or part options do not appear in them. They
belong on the basis sheet.
7. Basis sheet (form DOC-003-F1)
One row for each numbered requirement, in the same order. The row gives the limit, the need behind it with the
document and section it came from, the arithmetic where the limit was calculated, the parent specification’s limit,
and whether each approved source meets it with standard product. The sheet is filed with the ECO and is
internal to Precita.
8. Revision history of this procedure
Rev
Date
Description
D
14 May 2021
Added approval roles for wafers.
E
22 Aug 2023
Added section 6 after supplier pricing was found in a released specification.
F
03 Nov 2025
New section order. Requirement numbers and verification columns in one table. Basis sheet form
F1 added.
PRECITA INSTRUMENTS, INC.
DOC-003  Rev F
Uncontrolled when printed. Internal use.
Page 2 of 2
```

## EM-0461\_SM4\_wafer\_needs.pdf

[Open the file](inputs/EM-0461_SM4_wafer_needs.pdf) · PDF, 47 KB

```
--- page 1 of 2 ---
Engineering Memo EM-0461
To
From
Date
Henry Zhou, Victoria Fields, Rebecca Rahman
Tuan Bailey, Sensor Design
28 January 2026
Subject: SM4 sense die on 200 mm SOI. What the starting wafer has to do.
SM4 is the SM3 accelerometer moved to Cedar Mill’s 200 mm line, with a smaller anchor layout and the
new readout ASIC. Nominal layers stay as they were: 60 µm device layer, 2.0 µm buried oxide. This memo
lists what I need from the wafer. Where I say nothing, MS-0112 Rev C was fine.
1. Device layer thickness
Comb capacitance goes directly with device layer thickness, and so does scale factor. The new ASIC has
less gain trim than the old one. I have allocated ±1.0 % of scale factor to device layer thickness. That covers
every site on every wafer, not a wafer average.
In-plane resonance does not move with thickness, so there is no second constraint from the springs.
2. Thickness range within a wafer
I have no separate need here. The limit comes from how long the thin sites sit on the oxide while the thick
sites finish etching. Use Cedar Mill’s landing numbers (their section 4).
3. Buried oxide
Parasitic capacitance from the sense anchors to the handle loads the ASIC input. Total anchor footprint on
the sense node is 0.42 mm². The input budget allows 7.65 pF maximum from anchors to handle, thermal
oxide, fringe ignored. The upper limit is Cedar Mill’s, from release.
4. Crystal directions
Both wafers (100) as before. The springs are drawn parallel and perpendicular to the notch axis. They need
to lie within 2.0° of <110> in the device layer, worst case. Lithography alignment to the notch is better than
0.1° and can be ignored. The notch is cut in the handle, so both the notch and the bond rotation count.
5. Resistivity
Device layer: p-type boron, 0.010 to 0.020 Ω·cm, unchanged.
Handle: this one changes. On SM3 the handle floated, so we took any type. On SM4 it is tied to ground
through Cedar Mill’s front-side substrate contact, so it has to suit that contact (their section 5). Keep the 1
Ω·cm floor. Their back-to-front alignment looks through the handle in the infrared, and heavily doped
silicon is opaque.
6. Quality area
The die map runs out to 95 mm radius. I need full quality to that radius.
For thickness sites please ask for nine per wafer: center, four at 47 mm radius and four at 94 mm radius, at
0°, 90°, 180° and 270° from the notch.
Precita Instruments, Inc.
EM-0461
Internal. Do not forward outside Precita.
Page 1 of 2

--- page 2 of 2 ---
7. Handle thickness and back surface
Cedar Mill thins the bonded stack to 400 µm after capping, which takes off whatever is on the back. Handle
thickness and the back surface film make no difference to the finished die. Set them to suit the line. The back
has to be polished for the infrared alignment.
8. Critical characteristics
Device layer thickness, thickness range within a wafer, buried oxide thickness, device layer resistivity.
Henry has read this list for Process Integration and adds none. Resistivity by wafer can be taken on the
device wafer before bonding.
The cap wafer is a separate specification and will follow later.
T. Bailey
Precita Instruments, Inc.
EM-0461
Internal. Do not forward outside Precita.
Page 2 of 2
```

## MS-0112\_RevC.docx

[Open the file](inputs/MS-0112_RevC.docx) · Word document, 137 KB

**Wafer, SOI, 150 mm, 60 µm Device Layer, 2 µm Buried Oxide**

| Specification | MS-0112                                       | Revision  | C            |
|---------------|-----------------------------------------------|-----------|--------------|
| Part number   | 610-0112-01                                   | ECO       | ECO-2023-031 |
| Used on       | SM3 sense die (Arroyo Seco Micro 150 mm line) | Effective | 19 Apr 2023  |

| **Approval**        | **Name**        | **Signed**            |
|---------------------|-----------------|-----------------------|
| Sensor Design       | Tuan Bailey     | T. Bailey 14 Apr 2023 |
| Process Integration | Henry Zhou      | H. Zhou 14 Apr 2023   |
| Supplier Quality    | Victoria Fields | V. Fields 17 Apr 2023 |
| Supply Chain        | Marisol Gray    | M. Gray 17 Apr 2023   |
| Document Control    | Peggy George    | P. George 19 Apr 2023 |

#### 1. Scope

This specification covers 150 mm bonded silicon-on-insulator (SOI) wafers used as starting material for Precita SM3 accelerometer sense die. It defines construction, limits, inspection, marking, packaging and the records supplied with each lot.

#### 2. Applicable documents

The issue in effect on the date of the purchase order applies. Where this specification and a referenced document disagree, this specification governs.

| **Document**  | **Title**                                                                                                                       |
|---------------|---------------------------------------------------------------------------------------------------------------------------------|
| SEMI M1       | Specification for Polished Single Crystal Silicon Wafers                                                                        |
| SEMI M12      | Specification for Serial Alphanumeric Marking of the Front Surface of Wafers                                                    |
| SEMI MF26     | Test Methods for Determining the Orientation of a Semiconductive Single Crystal                                                 |
| SEMI MF42     | Test Methods for Conductivity Type of Extrinsic Semiconducting Materials                                                        |
| SEMI MF84     | Test Method for Measuring Resistivity of Silicon Wafers With an In-Line Four-Point Probe                                        |
| SEMI MF671    | Test Method for Measuring Flat Length on Wafers of Silicon and Other Electronic Materials                                       |
| SEMI MF847    | Test Methods for Measuring Crystallographic Orientation of Flats on Single Crystal Silicon Wafers by X-Ray Techniques           |
| SEMI MF1188   | Test Method for Interstitial Oxygen Content of Silicon by Infrared Absorption With Short Baseline                               |
| SEMI MF1390   | Test Method for Measuring Bow and Warp on Silicon Wafers by Automated Noncontact Scanning                                       |
| SEMI MF1530   | Test Method for Measuring Flatness, Thickness, and Total Thickness Variation on Silicon Wafers by Automated Noncontact Scanning |
| ANSI/ASQ Z1.4 | Sampling Procedures and Tables for Inspection by Attributes                                                                     |

#### 3. Requirements

##### 3.1 Construction

Fusion-bonded SOI. The buried oxide is thermal oxide, grown wet or dry at the supplier’s option, on the handle wafer before bonding. The bond is annealed at 1050 °C or higher for at least 2 hours. The device layer is ground and polished back from a bulk Czochralski wafer; epitaxial, implanted-cleave and SIMOX layers are not permitted. Both starting wafers are prime grade virgin silicon; reclaimed wafers are not permitted.

The fixed quality area (FQA) is the wafer surface excluding the outer 6 mm. Device layer, oxide, particle and void limits apply inside the FQA unless stated otherwise.

##### 3.2 Physical and electrical limits

| **Item** | **Characteristic**                                   | **Limit**                      | **Test method**               | **Frequency**                  |
|----------|------------------------------------------------------|--------------------------------|-------------------------------|--------------------------------|
| 1        | Diameter                                             | 150.0 ±0.2 mm                  | SEMI M1                       | Per lot, 2 wafers              |
| 2        | Primary flat length                                  | 57.5 ±2.5 mm                   | SEMI MF671                    | Per lot, 2 wafers              |
| 3        | Primary flat orientation                             | \<110\> ±1°                    | SEMI MF847                    | Per ingot                      |
| 4        | Secondary flat                                       | None                           | Visual                        | Per lot, 2 wafers              |
| 5        | Handle type and dopant                               | Any                            | SEMI MF42                     | Per ingot                      |
| 6        | Handle resistivity                                   | 1 Ω·cm minimum                 | SEMI MF84                     | Per ingot                      |
| 7        | Handle orientation                                   | \(100\) ±0.5°                  | SEMI MF26                     | Per ingot                      |
| 8        | Handle thickness, center                             | 625 ±15 µm                     | SEMI MF1530                   | Every wafer, before bond       |
| 9        | Interstitial oxygen, both wafers                     | 18 ppma maximum (IOC-88)       | SEMI MF1188                   | Per ingot                      |
| 10       | Buried oxide thickness                               | 2.0 ±0.2 µm                    | Ellipsometry or reflectometry | Per lot, 2 wafers, before bond |
| 11       | Device layer type and dopant                         | p-type, boron                  | SEMI MF42                     | Per ingot                      |
| 12       | Device layer resistivity                             | 0.010 to 0.020 Ω·cm            | SEMI MF84                     | Per ingot                      |
| 13       | Device layer orientation                             | \(100\) ±0.5°                  | SEMI MF26                     | Per ingot                      |
| 14       | Rotation, device layer to handle                     | ±1.0°                          | Supplier method               | Per lot, 2 wafers              |
| 15       | Device layer thickness                               | 60 ±1.0 µm                     | FTIR or IR interferometry     | Every wafer                    |
| 16       | Device layer thickness range, within wafer           | 2.0 µm maximum                 | FTIR or IR interferometry     | Every wafer                    |
| 17       | Device surface roughness                             | 0.5 nm RMS maximum, 10 × 10 µm | AFM                           | Per lot, 1 wafer               |
| 18       | Total thickness variation, finished wafer            | 8 µm maximum                   | SEMI MF1530                   | Every wafer                    |
| 19       | Bow, finished wafer                                  | ±120 µm                        | SEMI MF1390                   | Per lot, 5 wafers              |
| 20       | Warp, finished wafer                                 | 130 µm maximum                 | SEMI MF1390                   | Per lot, 5 wafers              |
| 21       | Edge terrace (device layer set back from wafer edge) | 3.0 mm maximum                 | Optical                       | Per lot, 2 wafers              |
| 22       | Back surface                                         | Polished; oxide stripped       | Visual                        | Every wafer                    |
| 23       | Bond voids                                           | No visible voids               | IR transmission               | Every wafer                    |
| 24       | Surface metals, each of Fe, Ni, Cr, Cu, Zn, Na, K    | 1 × 10¹¹ atoms/cm² maximum     | TXRF or VPD-ICP-MS            | Per quarter                    |
| 25       | Particles, device side, 0.5 µm and larger            | 50 per wafer maximum           | Laser surface scan            | Every wafer                    |

##### 3.3 Workmanship

Wafers shall be free of cracks, slip, haze, stains and scratches when viewed under collimated bright light. The edge profile shall be rounded and polished per SEMI M1.

(picture)

*Figure 1. Plan view and edge section*

#### 4. Inspection and acceptance

The supplier shall inspect at the frequency in the table above. Characteristics inspected by sample are accepted on zero failures; a failure requires inspection of every wafer in the lot for that characteristic.

Precita performs receiving inspection at San Francisco per ANSI/ASQ Z1.4, General Level II, AQL 1.0. Wafers that do not meet this specification may be returned at the supplier’s expense within 60 days of receipt.

The supplier shall not change starting material source, bond process, oxide process, polishing process or manufacturing site without written notice 90 days in advance and written acceptance from Precita.

#### 5. Marking

Each wafer shall carry a laser-scribed alphanumeric ID per SEMI M12 on the device side, parallel to and centered on the primary flat. IDs shall not repeat within or between lots.

#### 6. Packaging and shipment

Wafers are packed 25 per box in clean 150 mm polypropylene cassette-type shipping boxes, in a single sealed polyethylene bag, with foam overpack. One supplier lot per box. Each box is labeled with the Precita part number, purchase order, supplier lot and quantity.

Ship to: Precita Instruments, Inc., Receiving, 1475 Toland Street, San Francisco, CA 94124.

#### 7. Records

One certificate of conformance per lot, stating part number, specification revision, purchase order, supplier lot and quantity, with lot average values for items 6, 8, 10, 12, 15 and 16. The supplier keeps inspection records for 7 years.

Material shall meet current RoHS and REACH restrictions; a statement on the certificate is sufficient.

#### 8. Approved sources

| **Supplier**                         | **Supplier part number** |
|--------------------------------------|--------------------------|
| Caldera Silicon Corp., Vancouver, WA | CS6-BSOI-60-2            |
| Laurentide Silicon Inc., Bromont, QC | LSB-150-060-020-625      |

#### 9. Revision history

| **Rev** | **Date**    | **ECO**      | **Description**                                                                                   | **By**     |
|---------|-------------|--------------|---------------------------------------------------------------------------------------------------|------------|
| A       | 11 Jun 2019 | ECO-2019-058 | Initial release.                                                                                  | T. Bailey  |
| B       | 02 Mar 2021 | ECO-2021-017 | Added Laurentide as second source. Device layer thickness range was 3.0 µm.                       | H. Zhou    |
| C       | 19 Apr 2023 | ECO-2023-031 | Device layer resistivity was 0.005 to 0.020 Ω·cm. Added oxygen limit. Added 90-day change notice. | B. Johnson |

## NCR\_log\_MS-0112.xlsx

[Open the file](inputs/NCR_log_MS-0112.xlsx) · Excel workbook, 8 KB

**Sheet: NCR log**

| Nonconformance log, MS-0112 (610-0112-01), receipts Jan 2023 to Jan 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Owner: V. Fields, Supplier Quality. CS = Caldera, LS = Laurentide |   |   |   |   |   |   |   |   |   |
| NCR | Date | Supplier | Lot | Qty recd | Qty rej | Finding | Rev C item | Disposition | Spec action for next issue |
| 23-014 | 2023-02-08 | CS | C6-22312 | 25 | 3 | Device layer 58.7 to 58.9 µm at edge sites | 15 | Return | None |
| 23-041 | 2023-05-23 | LS | L1-4471 | 25 | 1 | Scratch, device side, 40 mm | 3.3 | Return | None |
| 23-058 | 2023-07-11 | CS | C6-23102 | 25 | 6 | Voids 0.8 to 3 mm under IR. Supplier says not visible on their system | 23 | Return, 3 disputed | Give a void size limit and an inspection method that resolves it. Scanning acoustic, every wafer |
| 23-077 | 2023-09-19 | CS | C6-23140 | 25 | 0 | Certificate gives lot averages. Two wafers out at etch, could not be traced to supplier data | 15 | Use as is | Thickness data by wafer and by site, in a file, not lot averages |
| 23-102 | 2023-12-05 | LS | L1-4620 | 25 | 2 | Edge chips 0.4 and 0.6 mm, no limit in spec | 3.3 | Use as is (1), scrap (1) | Edge chip limit: none over 0.25 mm radial depth. No cracks of any length |
| 24-009 | 2024-01-30 | CS | C6-23341 | 25 | 0 | Bag seal open on arrival | 6 | Reclean, use | See packing in next issue |
| 24-026 | 2024-03-14 | LS | L1-4702 | 25 | 25 | Box loaded with device side toward H-bar. Seven wafers started upside down | 6 | Use 18, scrap 7 | State device side direction and slot order in the box |
| 24-051 | 2024-06-04 | CS | C6-24018 | 25 | 1 | Particles 71 at 0.5 µm | 25 | Return | None |
| 24-063 | 2024-07-16 | LS | L1-4788 | 25 | 0 | Wafer IDs repeat IDs in lot L1-4702 | 5 | Use, re-ID in MES | Already in Rev C. Keep |
| 24-088 | 2024-10-08 | CS | C6-24166 | 25 | 2 | Device layer range 2.3 and 2.4 µm | 16 | Use as is | None |
| 25-012 | 2025-02-20 | CS | C6-23290 | 25 | 4 | Haze after 16 months in stock. Date of final clean not on box | 6 | Reclean, use 4 | Date of final clean on label. Shelf life stated |
| 25-037 | 2025-05-13 | LS | L1-4951 | 25 | 1 | Cracked in transit | 6 | Credit | None |
| 25-060 | 2025-08-26 | CS | C6-25077 | 25 | 1 | Scratch, back surface, 15 mm | 3.3 | Use as is | None |
| 25-081 | 2025-11-18 | LS | L1-5066 | 25 | 0 | Certificate quotes MS-0112 Rev B | 7 | Corrected certificate | None. Supplier corrected |
| 26-003 | 2026-01-22 | CS | C6-25201 | 25 | 1 | Device layer 61.2 µm at center | 15 | Return | None |

**Sheet: Notes for MS-0147**

| Notes for MS-0147 |   |
|---|---|
| V. Fields, 09 Feb 2026 |   |
| No. | Note |
| 1 | The 200 mm wafers go straight to Cedar Mill. We will not see them in San Francisco and have no 200 mm gauge, so acceptance is on the supplier’s data. Take out our receiving inspection and the Z1.4 reference. |
| 2 | Certificate and the full data file come to sqa@precitainstruments.com at least 2 working days before the wafers arrive. One file can serve us and Cedar Mill. It needs the nine thickness sites and the other by-wafer values. |
| 3 | Buried oxide by wafer: measured on the handle before bonding is fine, same nine sites. |
| 4 | Keep the 60 days for returns, counted from receipt at Cedar Mill. Keep 90-day change notice and 7-year records. |
| 5 | Sampled characteristics: carry over the Rev C frequencies unless Tuan or Cedar Mill need every wafer. |

## RFI-2026-003\_supplier\_capability.xlsx

[Open the file](inputs/RFI-2026-003_supplier_capability.xlsx) · Excel workbook, 9 KB

**Sheet: Capability**

| 200 mm bonded SOI, 60 µm / 2 µm: supplier answers to RFI-2026-003 |   |   |   |   |
|---|---|---|---|---|
| Standard = list product. Option = needs a separate quote line or a selection. Compiled by M. Gray, 06 Feb 2026 |   |   |   |   |
| Characteristic | Laurentide: standard | Laurentide: option | Hokuei: standard | Hokuei: option |
| Supplier part number | LSB-200-060-020-725 | add suffix per option | HB8-60/2.0-725 | add suffix per option |
| Diameter / orientation feature | 200.0 ±0.2 mm, notch &lt;110&gt; ±1°, SEMI M1 |   | 200.0 ±0.2 mm, notch &lt;110&gt; ±1°, SEMI M1 |   |
| Handle growth, orientation | CZ, (100) ±0.5° |   | CZ, (100) ±0.5° |   |
| Handle type and resistivity | p-type B, 1 to 20 Ω·cm | p-type B, 0.01 to 0.02 Ω·cm | p-type B, 1 to 30 Ω·cm | -R20: ingot selected to 1 to 20 Ω·cm. No charge, must be on the order |
| Handle thickness, center | 725 ±10 µm | 725 ±5 µm | 725 ±15 µm | -T10: 725 ±10 µm, +4 % |
| Interstitial oxygen | ≤ 16 ppma (IOC-88) |   | ≤ 17 ppma (IOC-88) |   |
| Buried oxide, thermal | 2.0 µm ±5 % | ±3 % | 2.0 ±0.08 µm |   |
| Device layer type and resistivity | CZ p-type B, 10 to 20 mΩ·cm |   | CZ p-type B, 0.010 to 0.020 Ω·cm |   |
| Device layer orientation | (100) ±0.5° |   | (100) ±0.5° |   |
| Rotation, device to handle | ±1.0° | ±0.3° | ±0.5° |   |
| Device layer thickness, all sites | 60 ±0.5 µm | 60 ±0.3 µm, +18 % | 60 ±0.5 µm | 60 ±0.2 µm, +35 % |
| Device layer range within wafer | ≤ 0.8 µm | ≤ 0.5 µm with ±0.3 above | ≤ 1.0 µm | ≤ 0.4 µm with ±0.2 above |
| Device surface roughness, 10 × 10 µm | ≤ 0.3 nm RMS |   | ≤ 0.3 nm RMS |   |
| Total thickness variation, finished | ≤ 5 µm |   | ≤ 5 µm |   |
| Bow / warp, back oxide kept | ≤ 40 / ≤ 60 µm |   | ≤ 50 / ≤ 60 µm |   |
| Bow / warp, back oxide stripped | ≤ 160 / ≤ 170 µm |   | Not guaranteed. Bow typically 140 µm |   |
| Back oxide | Kept or stripped, same price. Grown with the buried oxide, so same thickness and tolerance |   | Kept or stripped, same price. Grown with the buried oxide, so same thickness and tolerance |   |
| Back surface under oxide | Polished |   | Polished |   |
| Edge terrace width | 2.0 ±0.5 mm |   | 1.5 to 3.0 mm |   |
| Edge exclusion | 5 mm | 3 mm | 5 mm |   |
| Bond voids | None ≥ 0.5 mm, scanning acoustic, every wafer |   | None ≥ 0.3 mm, scanning acoustic, every wafer |   |
| Edge chips | None &gt; 0.2 mm radial |   | None &gt; 0.25 mm radial |   |
| Particles, device side, ≥ 0.3 µm | ≤ 30 per wafer | ≤ 15 | ≤ 20 per wafer |   |
| Surface metals, each | ≤ 5E10 atoms/cm² (Na, K, Ca, Cr, Fe, Ni, Cu, Zn) |   | ≤ 1E10 atoms/cm² (same list) |   |
| Wafer ID | Front alphanumeric, SEMI M12 | -DM: back surface data matrix, SEMI T7, US\$650 setup | Back surface data matrix, SEMI T7 |   |
| Device thickness data | 5 sites per wafer, CSV | -9S: 9 sites per wafer, our positions. No charge, must be on the order | 9 sites per wafer, our positions, CSV |   |
| Packing | 25-slot PP box, double bag, N2, foil outer |   | 25-slot PP box, double bag, N2, foil outer |   |

**Sheet: Commercial**

| Commercial answers |   |   |
|---|---|---|
| Budgetary only, not valid for ordering |   |   |
| Item | Laurentide Silicon Inc. | Hokuei Wafer Co., Ltd. |
| Place | Bromont, QC | Toyama, Japan |
| Contact | Beverly Edwards, beverly.edwards@laurentidesilicon.com | US sales desk, us-sales@hokueiwafer.com |
| Minimum order | 25 wafers | 25 wafers |
| Budgetary price at 75 wafers, standard product | US\$395 each | US\$362 each |
| Lead time from order | 14 weeks | 16 weeks |
| Ships direct to Hillsboro | Yes | Yes, via Portland |
| Answer received | 2026-01-30 | 2026-02-04 |
| 150 mm source today | Yes | No |

**Sheet: Contact log**

| RFI-2026-003 contact log |   |   |
|---|---|---|
| Date | Supplier | Note |
| 2026-01-14 | All three | RFI sent by email. |
| 2026-01-16 | Caldera Silicon Corp. | Declined. No 200 mm bonding line. Will support 150 mm CS6-BSOI-60-2 through end of year. |
| 2026-01-30 | Laurentide | Answers received, two follow-up questions on terrace and back oxide. |
| 2026-02-03 | Laurentide | Follow-up answered, sheet updated. |
| 2026-02-04 | Hokuei | Answers received, complete. |
| 2026-02-06 | Both | Asked for a controlled specification before they quote firm. |
