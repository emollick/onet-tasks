# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MSL\_keying\_guide\_rev7.docx

[Open the file](inputs/MSL_keying_guide_rev7.docx) · Word document, 39 KB

Falling Creek Paint Co., Traffic. Rev 7, January 5, 2026. Owner: Olivia Holmes, TMS support.

Use this for freight that did not come into the TMS by EDI. Key the week into the MSL template, and the loader writes each tab to the shipment table of the same name.

#### General

- One SHIPMENT row per live BOL, in scan order. Skip voids. A multi-stop truckload gets a row for each stop's BOL, all with the same load, PRO, trailer and seal.

- SHIP_ID is M plus six digits. Carry on from the last number used, which is on the batch slip.

- Key quantities and weights as the BOL shows them, even if the delivery came up short, over, damaged or refused. The difference goes on the EXCEPTION tab.

- Weights are whole pounds. Convert kg line by line (x 2.20462) and round each line.

- IDs and reference numbers are text. Keep leading zeros.

- Dates are real Excel dates, mm/dd/yyyy. Times are 24-hour text, HH:MM.

- If a document does not show something, leave the cell blank. Do not key N/A or zeros.

- Do not add, rename or move columns or tabs. Save as MSL\_ plus the batch ID, .xlsx.

#### SHIPMENT tab

| **Field**                        | **How to key it**                                                                                                                                                     |
|----------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **SHIP_ID, BATCH_ID**            | Both are covered by the batch slip.                                                                                                                                   |
| **BOL_NO**                       | As printed, with dashes and suffixes, no spaces.                                                                                                                      |
| **PRO_NO**                       | Letters and digits only, no spaces or dashes. Blank for private fleet.                                                                                                |
| **LOAD_NO, TRAILER_NO, SEAL_NO** | Truckload and private fleet only.                                                                                                                                     |
| **STOP_NO**                      | Stop number on a multi-stop load. Everything else is 1.                                                                                                               |
| **SCAC, MODE**                   | From LK_CARRIER.                                                                                                                                                      |
| **DIRECTION, TERMS**             | Codes are on LK_CODES. Terms come from the BOL.                                                                                                                       |
| **FCP_PAYS**                     | Y if the carrier's freight bill comes to Falling Creek, N if it goes to someone else. Private fleet is N because there is no bill. Freight audit pulls on this field. |
| **ORIG_LOC, DEST_LOC**           | From LK_LOCATION. Match on street address, since several dealers and vendors have more than one site.                                                                 |
| **SHIP_DATE**                    | Date the driver signed for pickup, not the BOL date.                                                                                                                  |
| **REQ_DLV_DATE**                 | Deliver-by date on the BOL.                                                                                                                                           |
| **APPT_TIME**                    | Delivery appointment time, when there was one.                                                                                                                        |
| **DLV_DATE, ARR_TIME, DEP_TIME** | Final delivery, from the delivery receipt or our receiving stamp.                                                                                                     |
| **SIGNED_BY**                    | Printed name or initials of the receiver, as written.                                                                                                                 |
| **HU_QTY, PKG_QTY, BOL_WT_LB**   | Shipment totals. Each must equal the sum of its lines.                                                                                                                |
| **CARR_WT_LB**                   | LTL only. Weight on the carrier's delivery receipt, including any reweigh.                                                                                            |
| **HAZ_FLAG**                     | Y if any line is HAZ = Y. Limited quantity alone does not set the flag.                                                                                               |
| **ORDER_REF**                    | Our own number with its prefix and no space: SO, PO, TO or RMA. Vendors often leave the PO prefix off, so add it (PO77-20115).                                        |
| **CUST_PO**                      | Dealer's PO as printed on the BOL.                                                                                                                                    |
| **REMARKS**                      | Optional, 60 characters.                                                                                                                                              |

#### SHIP_LINE tab

| **Field**                     | **How to key it**                                                                                                                |
|-------------------------------|----------------------------------------------------------------------------------------------------------------------------------|
| **LINE_NO**                   | 1, 2, 3 in BOL order.                                                                                                            |
| **COMM_CODE**                 | From LK_COMMODITY. Go by what the product is.                                                                                    |
| **HU_QTY, HU_TYPE**           | If a line rides on the same pallet as the line above it, key HU_QTY 0 and HU_TYPE PLT so the pallets are not counted twice.      |
| **PKG_QTY, PKG_TYPE, WT_LB**  | From the BOL line. Package codes are on LK_CODES.                                                                                |
| **CLASS**                     | Freight class, LTL only.                                                                                                         |
| **HAZ**                       | N, LQ or Y.                                                                                                                      |
| **UN_NO, HAZ_CLASS, PKG_GRP** | Fill in for LQ and Y lines from the shipping description. UN_NO keeps its UN. Packing group is I, II or III. Aerosols have none. |

#### ACCESSORIAL tab

One row per service. Key what was performed, from the delivery receipt, and not what the BOL asked for. ACC_QTY is 1 except for detention.

- HAZ: once per LTL shipment with a fully regulated line.

- DET: truckload carriers only. ACC_QTY is the minutes past the carrier's FREE_MIN on LK_CARRIER. The clock starts at the appointment time or the arrival, whichever is later. With no appointment it starts at arrival. No row if the truck left inside free time.

#### EXCEPTION tab

One row per exception, tied to the BOL line it belongs to. EXC_QTY is in packages (cases, pails, cartons, bags), not pallets. EXC_NOTE is the receiver's note as written. A note that is not about short, over, damaged or refused freight does not need a row.

#### BATCH_CTL tab

Enter the three control totals from the batch slip, the batch ID, your name and the date. KEYED and DIFF calculate. All three differences must be 0 before the file is sent.

#### Example

From batch 2026-W12. LTL, two lines on two pallets, one pail damaged.

SHIPMENT (main fields)

| **Field** | **Value**  | **Field**  | **Value** |
|-----------|------------|------------|-----------|
| SHIP_ID   | M048107    | TERMS      | PPD       |
| BOL_NO    | 0718544    | FCP_PAYS   | Y         |
| PRO_NO    | 0412263915 | HU_QTY     | 2         |
| SCAC      | TWMF       | PKG_QTY    | 54        |
| MODE      | LTL        | BOL_WT_LB  | 2,898     |
| DIRECTION | OB         | CARR_WT_LB | 2,898     |
| STOP_NO   | 1          | HAZ_FLAG   | N         |

SHIP_LINE

| **Field**                 | **Line 1** | **Line 2**     |
|---------------------------|------------|----------------|
| SHIP_ID                   | M048107    | M048107        |
| LINE_NO                   | 1          | 2              |
| COMM_CODE                 | LTXP       | ALKP           |
| HU_QTY, HU_TYPE           | 1, PLT     | 1, PLT         |
| PKG_QTY, PKG_TYPE         | 30, PAIL   | 24, CS         |
| WT_LB                     | 1,845      | 1,053          |
| CLASS                     | 55         | 55             |
| HAZ                       | N          | LQ             |
| UN_NO, HAZ_CLASS, PKG_GRP |            | UN1263, 3, III |

ACCESSORIAL: M048107, LFT, 1. EXCEPTION: M048107, line 1, DMG, 1, PAIL, "1 pail dented lid off".

## MSL\_template\_rev7.xlsx

[Open the file](inputs/MSL_template_rev7.xlsx) · Excel workbook, 37 KB

**Sheet: SHIPMENT**

| SHIP\_ID | BATCH\_ID | BOL\_NO | PRO\_NO | LOAD\_NO | STOP\_NO | SCAC | MODE | DIRECTION | TERMS | FCP\_PAYS | ORIG\_LOC | DEST\_LOC | SHIP\_DATE | REQ\_DLV\_DATE | APPT\_TIME |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (more columns in the original file)

**Sheet: SHIP\_LINE**

| SHIP\_ID | LINE\_NO | COMM\_CODE | HU\_QTY | HU\_TYPE | PKG\_QTY | PKG\_TYPE | WT\_LB | CLASS | HAZ | UN\_NO | HAZ\_CLASS | PKG\_GRP |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: ACCESSORIAL**

| SHIP\_ID | ACC\_CODE | ACC\_QTY |
|---|---|---|

**Sheet: EXCEPTION**

| SHIP\_ID | LINE\_NO | EXC\_CODE | EXC\_QTY | EXC\_UOM | EXC\_NOTE |
|---|---|---|---|---|---|

**Sheet: BATCH\_CTL**

| CONTROL | SLIP | KEYED | DIFF |
|---|---|---|---|
| Shipments |   | 0 | 0 |
| Handling units |   | 0 | 0 |
| BOL weight, lb |   | 0 | 0 |
| BATCH\_ID |   |   |   |
| KEYED\_BY |   |   |   |
| KEYED\_DATE |   |   |   |

**Sheet: LK\_CARRIER**

| SCAC | CARRIER\_NAME | MODE | STATUS | FREE\_MIN | NOTE |
|---|---|---|---|---|---|
| AFSQ | Albemarle Freight System | LTL | A |   |   |
| BRXL | Blue Ridge Xpress Lines | LTL | A |   |   |
| CHKT | Chickahominy Transport Co. | TL | A | 120 | Bulk bag and dry van |
| CSFE | Cape Fear Southern Express | LTL | A |   | NC coast backup |
| FCPF | Falling Creek Paint Co. Private Fleet | PF | A |   | Our trucks. No PRO, no freight bill |
| GLNC | Great Lakes &amp; Niagara Cartage | LTL | A |   | US/Canada |
| HRDY | Hampton Roads Drayage | TL | I |   | Contract ended 12/31/2025 |
| PWDD | Piedmont &amp; Western Dedicated | TL | A | 90 | Truckload and multi-stop. Bills separately from PWTL |
| PWTL | Piedmont &amp; Western Truck Lines | LTL | A |   | LTL division |
| SQHG | Susquehanna Haulage | TL | A | 90 |   |
| TWMF | Tidewater Motor Freight | LTL | A |   |   |

**Sheet: LK\_LOCATION**

| LOC\_CODE | TYPE | NAME | ADDRESS | CITY | ST | ZIP | STATUS |
|---|---|---|---|---|---|---|---|
| RIC01 | DC | Falling Creek Paint Co. - Richmond Plant &amp; DC | 2850 Commerce Rd | Richmond | VA | 23224 | A |
| RIC02 | Warehouse | Falling Creek Paint Co. - Bellwood Raw Materials Whse | 8120 Reymet Spur Rd | North Chesterfield | VA | 23237 | A |
| ROA01 | DC | Falling Creek Paint Co. - Salem DC | 1460 Intervale Park Dr | Salem | VA | 24153 | A |
| RDU01 | DC | Falling Creek Paint Co. - Garner DC | 515 Waterfield Commerce Ct | Garner | NC | 27529 | A |
| HAG01 | DC | Falling Creek Paint Co. - Hagerstown DC | 16920 Halfway Industrial Ln | Hagerstown | MD | 21740 | A |
| CPK01 | DC | Falling Creek Paint Co. - Chesapeake DC | 1204 Cavalier Yard Rd | Chesapeake | VA | 23323 | A |
| ST004 | Store | Falling Creek Paint Store 004 | 7710 W Broad St | Richmond | VA | 23294 | A |
| ST009 | Store | Falling Creek Paint Store 009 | 3345 Plank Rd | Fredericksburg | VA | 22407 | A |
| ST013 | Store | Falling Creek Paint Store 013 | 1912 Wards Rd | Lynchburg | VA | 24502 | A |
| ST017 | Store | Falling Creek Paint Store 017 | 640 Timberlake Crossing | Lynchburg | VA | 24502 | A |
| ST022 | Store | Falling Creek Paint Store 022 | 2205 Riverside Dr | Danville | VA | 24540 | A |
| ST026 | Store | Falling Creek Paint Store 026 | 418 Bill Tuck Hwy | South Boston | VA | 24592 | A |
| ST031 | Store | Falling Creek Paint Store 031 | 5108 Williamson Rd | Roanoke | VA | 24012 | I |
| ST038 | Store | Falling Creek Paint Store 038 | 2640 Capital Blvd | Raleigh | NC | 27604 | A |
| D4012 | Dealer | Nansemond Hardware &amp; Supply | 311 E Washington St | Suffolk | VA | 23434 | A |
| D4019 | Dealer | Augusta Paint &amp; Decorating | 1025 Greenville Ave | Staunton | VA | 24401 | A |
| D4020 | Dealer | Augusta Paint &amp; Decorating - Waynesboro | 226 W Main St | Waynesboro | VA | 22980 | A |
| D4033 | Dealer | Rappahannock Building Supply | 470 N Main St | Kilmarnock | VA | 22482 | A |
| D4034 | Dealer | Rappahannock Building Supply - Warsaw | 5211 Richmond Rd | Warsaw | VA | 22572 | I |
| D4047 | Dealer | Valley Growers Cooperative - Farm Store | 880 S High St | Harrisonburg | VA | 22801 | A |
| D4048 | Dealer | Valley Growers Cooperative - Central Warehouse | 2415 Acorn Dr | Harrisonburg | VA | 22802 | A |
| D4055 | Dealer | Pasquotank Marine &amp; Paint | 1309 Weeksville Rd | Elizabeth City | NC | 27909 | A |
| D4061 | Dealer | Meherrin River Regional Schools - Maintenance Shop | 105 Ruffin St | Emporia | VA | 23847 | A |
| D4072 | Dealer | Blackwater Painting Contractors LLC | 2218 Plank Rd | Farmville | VA | 23901 | A |
| D4080 | Dealer | Rivanna Paint Center - Pantops | 1840 Richmond Rd | Charlottesville | VA | 22911 | A |
| D4081 | Dealer | Rivanna Paint Center - Seminole | 3290 Seminole Trl | Charlottesville | VA | 22911 | A |
| D4094 | Dealer | Essex Farm &amp; Home | 1650 Tappahannock Blvd | Tappahannock | VA | 22560 | A |
| D4103 | Dealer | Lynnhaven Decorating Center | 2744 Virginia Beach Blvd | Virginia Beach | VA | 23452 | A |
| D4110 | Dealer | New River Paint &amp; Glass | 402 Harper Rd | Beckley | WV | 25801 | A |
| D4118 | Dealer | Maury River Hardware | 19 E Nelson St | Lexington | VA | 24450 | A |
| D4125 | Dealer | Eastern Shore Coatings Supply | 912 S Salisbury Blvd | Salisbury | MD | 21801 | A |
| D4131 | Dealer | Tar River Building Center | 2101 Sunset Ave | Rocky Mount | NC | 27804 | A |
| D4139 | Dealer | Piedmont Painters Supply | 1415 S Main St | Culpeper | VA | 22701 | A |
| D4144 | Dealer | Tuckahoe Decorating | 9012 Patterson Ave | Richmond | VA | 23229 | A |
| D4150 | Dealer | Colonial Hardware &amp; Paint | 1230 Merrimac Trl | Williamsburg | VA | 23185 | A |
| D4158 | Dealer | Crater Road Paint Co. | 2760 S Crater Rd | Petersburg | VA | 23805 | A |
| V2004 | Vendor | North Shore Pigments Ltd. | 145 Burlington St E | Hamilton | ON | L8L 4G8 | A |
| V2011 | Vendor | Coosa Valley Carbonates | 3600 Quarry Rd | Sylacauga | AL | 35150 | A |
| V2016 | Vendor | Patapsco Solvents &amp; Chemical | 1701 Fairfield Dock Rd | Baltimore | MD | 21226 | A |
| V2023 | Vendor | Harbor Titanium Products - Corporate Office | 200 International Cir | Hunt Valley | MD | 21030 | A |
| V2024 | Vendor | Harbor Titanium Products - Locust Pt Whse | 1450 Hull Yard St | Baltimore | MD | 21230 | A |
| V2030 | Vendor | Lehigh Valley Can &amp; Pail | 2125 Race Street Ext | Allentown | PA | 18109 | A |
| V2037 | Vendor | Catawba Brush &amp; Roller Co. | 980 Linwood Mill Rd | Gastonia | NC | 28052 | A |
| V2042 | Vendor | Guilford Label &amp; Carton | 4415 Burnt Poplar Rd | Greensboro | NC | 27409 | A |
| V2049 | Vendor | Haw River Specialty Chemical | 1130 Plantation Dr | Burlington | NC | 27215 | A |
| V2055 | Vendor | Delmarva Emulsions | 77 Port Penn Rd | New Castle | DE | 19720 | A |
| V2061 | Vendor | Kaolin Belt Minerals | 510 Deepstep Rd | Sandersville | GA | 31082 | I |

**Sheet: LK\_COMMODITY**

| COMM\_CODE | DESCRIPTION | GROUP | USUAL\_HAZMAT |
|---|---|---|---|
| LTXP | Paint, primer or stain, water-based (latex/acrylic) | Finished | Non-regulated |
| ALKP | Paint, primer, stain, varnish or enamel, solvent-based | Finished | UN1263 |
| THIN | Thinners and reducers (paint related material) | Finished | UN1263 |
| AERO | Aerosol spray paint | Finished | UN1950 |
| COLR | Colorants, tinting | Finished | Non-regulated |
| SNDR | Sundries: brushes, rollers, trays, tape, drop cloths | Finished | Non-regulated |
| FIXT | Store fixtures, displays, shakers and tint equipment | Finished | Non-regulated |
| TIO2 | Titanium dioxide | Raw | Non-regulated |
| PIGM | Pigments, dry, other than TiO2 | Raw | Non-regulated |
| EXTD | Extenders: calcium carbonate, clay, talc | Raw | Non-regulated |
| RESN | Resins and emulsions, water-based | Raw | Non-regulated |
| RSNH | Resin solutions, solvent-based | Raw | UN1866 |
| SOLV | Solvents, raw | Raw | Various, class 3 |
| ADDT | Additives: ammonia, defoamers, thickeners, biocides | Raw | Various |
| CANS | Cans, pails and lids, empty | Packaging | Non-regulated |
| PKGM | Labels, cartons and other packaging | Packaging | Non-regulated |

**Sheet: LK\_CODES**

| FIELD | CODE | MEANING |
|---|---|---|
| MODE | LTL | Less than truckload |
| MODE | TL | Truckload, including multi-stop |
| MODE | PF | Private fleet |
| DIRECTION | OB | Outbound: our site to a company store or dealer |
| DIRECTION | IB | Inbound: vendor to our site |
| DIRECTION | XF | Transfer: our site to our site (plant, DC, warehouse) |
| DIRECTION | DS | Drop ship: vendor direct to a dealer or store |
| DIRECTION | RT | Return: dealer or store back to us |
| TERMS | PPD | Prepaid |
| TERMS | PPA | Prepaid and add |
| TERMS | COL | Collect |
| TERMS | TPB | Third party billing |
| HU\_TYPE | PLT | Pallet |
| HU\_TYPE | CTN | Loose carton |
| HU\_TYPE | DRM | Loose drum |
| PKG\_TYPE | CS | Case |
| PKG\_TYPE | PAIL | Pail |
| PKG\_TYPE | DRUM | Drum |
| PKG\_TYPE | BAG | Bag |
| PKG\_TYPE | BULK | Bulk bag / supersack |
| PKG\_TYPE | CTN | Carton |
| PKG\_TYPE | EA | Each |
| HAZ | N | Not regulated |
| HAZ | LQ | Limited quantity |
| HAZ | Y | Fully regulated |
| ACC\_CODE | APT | Appointment / notify before delivery |
| ACC\_CODE | DET | Detention |
| ACC\_CODE | HAZ | Hazmat |
| ACC\_CODE | INS | Inside delivery |
| ACC\_CODE | LAD | Limited access delivery |
| ACC\_CODE | LFP | Liftgate at pickup |
| ACC\_CODE | LFT | Liftgate at delivery |
| ACC\_CODE | RDL | Redelivery |
| ACC\_CODE | RES | Residential delivery |
| ACC\_CODE | SSG | Sort and segregate |
| EXC\_CODE | SHT | Short |
| EXC\_CODE | OVR | Over |
| EXC\_CODE | DMG | Damaged |
| EXC\_CODE | RFS | Refused |

## W16\_manual\_BOL\_POD\_scans.pdf

[Open the file](inputs/W16_manual_BOL_POD_scans.pdf) · PDF, 412 KB

```
--- page 1 of 44 ---
FALLING CREEK PAINT CO.  -  TRAFFIC DEPT
MANUAL SHIPMENT BATCH SLIP
Batch ID
2026-W16
Delivered
Mon 04/13/2026 - Fri 04/17/2026
Prepared by
C. Torres, Traffic     04/20/2026
Last SHIP_ID used (W15)
M048211
Pages in scan, with this slip
44
CONTROL TOTALS  (adding machine, off the BOLs, voids left out)
Shipments to key
26
   LTL
16
   Truckload
7
   Private fleet
3
Handling units
205
BOL weight, lb (kg converted)
305,413
Scanned in delivery date order. BOL first, then the carrier delivery receipt for LTL. Truckload and private fleet are signed on the BOL.
2026-W16 MANUAL   PAGE 001 OF 044

--- page 2 of 44 ---
FC FALLING CREEK PAINT CO.
Richmond, Virginia  |  Traffic 804-555-0142
STRAIGHT BILL OF LADING
Short form - Original - Not negotiable
SHIP FROM
Falling Creek Paint Co. - Richmond Plant & DC
2850 Commerce Rd
Richmond, VA 23224
SHIP TO
Nansemond Hardware & Supply
311 E Washington St
Suffolk, VA 23434
BOL NO.
0718790
CARRIER
Tidewater Motor Freight
LOAD NO.
-
STOP
-
TRAILER
-
SEAL
-
TIDEWATER MOTOR FREIGHT  PRO
041 226834 7
BOL DATE
04/10/2026
DELIVER BY
04/14/2026
DELIVERY APPT
-
OUR ORDER
SO4410283
CUSTOMER PO
N-20871
FREIGHT TERMS
Ppd
Collect
3rd
SPECIAL INSTRUCTIONS
LIFTGATE REQUIRED. CALL FOR DELIVERY APPT.
HU QTY
TYPE
PKG QTY
PKG
WEIGHT LB
HM
COMMODITY DESCRIPTION
CLASS
2
PLT
72
CS
3,546
Interior latex, eggshell, 4/1 gal
55
1
PLT
18
CS
801
X
UN1263, Paint, 3, PG III, LTD QTY
Alkyd enamel, gloss, 4/1 gal
55
3
90
4,347
TOTALS   (weights are gross, pallets included)
This is to certify that the above named materials are properly classified, described, packaged, marked and labeled, and are in proper condition for transportation
according to the applicable regulations of the DOT. Received subject to the rate agreement between shipper and carrier in effect on the date of shipment. 24 hr emergency contact 804-555-0199.
SHIPPER SIGNATURE / DATE
CARRIER SIGNATURE / PICKUP DATE
LTL: see carrier delivery receipt for delivery date, times and signature.
2026-W16 MANUAL   PAGE 002 OF 044

--- page 3 of 44 ---
TIDEWATER MOTOR FREIGHT
DELIVERY RECEIPT
PRO NUMBER
041 226834 7
SHIPPED
04/10/2026
TERMS
PREPAID
SHIPPER
Falling Creek Paint Co. - Richmond Plant & DC
2850 Commerce Rd
Richmond, VA 23224
CONSIGNEE
Nansemond Hardware & Supply
311 E Washington St
Suffolk, VA 23434
SHIPPER B/L
0718790
PO / REF
N-20871
DELIVERY APPT
04/13 10:00
HU
PIECES
DESCRIPTION
CLASS
WEIGHT
2
72 CS
Interior latex, eggshell, 4/1 gal
55
1
18 CS
UN1263, Paint, 3, PG III, LTD QTY
55
3
TOTAL HANDLING UNITS
4,347 LB
SERVICES PERFORMED AT PICKUP / DELIVERY (driver marks)
Liftgate delivery
Liftgate pickup
Appt / notify
Inside delivery
Limited access
Residential
Sort & segregate
Redelivery
Hazmat
DELIVERED
ARRIVE
DEPART
PRINT NAME
SIGNATURE
EXCEPTIONS / REMARKS
Consignee: note shortage or damage before signing. Claims subject to carrier rules tariff.
2026-W16 MANUAL   PAGE 003 OF 044

--- page 4 of 44 ---
Guilford Label & Carton
4415 Burnt Poplar Rd  -  Greensboro, NC 27409
UNIFORM STRAIGHT BILL OF LADING
SHIPPER
Guilford Label & Carton
4415 Burnt Poplar Rd
Greensboro, NC 27409
CONSIGNEE
Falling Creek Paint Co. - Richmond Plant & DC
2850 Commerce Rd
Richmond, VA 23224
B/L NUMBER
GL-30518
DATE
04/10/2026
CARRIER
Albemarle Freight System
FALLING CREEK P.O.
77-20418
FREIGHT
COLLECT
ALBEMARLE FREIGHT  PRO
771-40388-2
H.U.
PKGS
KIND
DESCRIPTION (HM = X)
WEIGHT LB
CLASS
2
48
CTN
Printed can labels, rolls, in cartons
1,530
70
2
48
TOTAL
1,530
Received in apparent good order, except as noted, the property described above, subject to the terms of the uniform straight bill of lading.
Shipper
Driver / date picked up
2026-W16 MANUAL   PAGE 004 OF 044

--- page 5 of 44 ---
ALBEMARLE FREIGHT SYSTEM
Durham - Greensboro - Raleigh - Richmond - Norfolk
FREIGHT BILL / PRO NO.
771-40388-2
DELIVERY COPY
SHIPPER
Guilford Label & Carton
4415 Burnt Poplar Rd
Greensboro, NC 27409
CONSIGNEE
Falling Creek Paint Co. - Richmond Plant & DC
2850 Commerce Rd
Richmond, VA 23224
PICKED UP 04/10/2026    B/L GL-30518    REF PO77-20418    CHARGES COLLECT
2 PLT 48 CTN  Printed can labels, rolls, in cartons
CL 70
PIECES 2    WEIGHT 1,530 LB
SERVICE CODES: 
NONE
DATE DELIVERED
TIME IN
TIME OUT
RECEIVED BY - PRINT
SIGNATURE
SHORT / OVER / DAMAGED / NOTES
2026-W16 MANUAL   PAGE 005 OF 044

--- page 6 of 44 ---
LEHIGH VALLEY CAN & PAIL
2125 Race Street Ext, Allentown, PA 18109
BILL OF LADING
B/L # LV0088213
Ship date:
04/10/2026
Customer P.O.:
PO 77-20377
FCP load no.:
L61158
Carrier:
Susquehanna Haulage
Carrier pro no.:
SQ118204
Trailer / seal:
SQ53310 / 4471906
Deliver by:
04/13/2026
Dock appt:
04/13/2026 09:00
Freight:
PREPAID & ADD
SHIPPED FROM:
Lehigh Valley Can & Pail
2125 Race Street Ext
Allentown, PA 18109
CONSIGNED TO:
Falling Creek Paint Co. - Richmond Plant & DC
2850 Commerce Rd
Richmond, VA 23224
PALLETS
PIECES
UNIT
DESCRIPTION OF ARTICLES
GROSS WT (LB)
20
8,960
EA
1 gal steel paint cans w/ plugs, empty, bulk palletized
6,720
6
720
EA
5 gal plastic pails w/ lids, empty, nested
1,710
26
9,680
TOTAL
8,430
Received in apparent good order, except as noted, the property described above, subject to the terms of the uniform straight bill of lading.
Shipper
Driver / date picked up
RECEIVED - FALLING CREEK PAINT CO. - RICHMOND PLANT & DC
DATE
TIME IN
TIME OUT
REC'D BY
NOTES
2026-W16 MANUAL   PAGE 006 OF 044

--- page 7 of 44 ---
FC FALLING CREEK PAINT CO.
Richmond, Virginia  |  Traffic 804-555-0142
STRAIGHT BILL OF LADING
Short form - Original - Not negotiable
SHIP FROM
Falling Creek Paint Co. - Richmond Plant & DC
2850 Commerce Rd
Richmond, VA 23224
SHIP TO
Falling Creek Paint Store 026
418 Bill Tuck Hwy
South Boston, VA 24592
BOL NO.
0718812
CARRIER
Piedmont & Western Dedicated
LOAD NO.
L61173
STOP
1 of 3
TRAILER
PW4827
SEAL
0092251
CARRIER PRO
D884190
BOL DATE
04/13/2026
DELIVER BY
04/13/2026
DELIVERY APPT
-
OUR ORDER
SO4410311
CUSTOMER PO
-
FREIGHT TERMS
Ppd
Collect
3rd
SPECIAL INSTRUCTIONS
None
HU QTY
TYPE
PKG QTY
PKG
WEIGHT LB
HM
COMMODITY DESCRIPTION
CLASS
3
PLT
108
CS
5,319
Interior latex, eggshell, 4/1 gal
1
PLT
22
CTN
485
Paint sundries: roller covers, trays, tape
4
130
5,804
TOTALS   (weights are gross, pallets included)
This is to certify that the above named materials are properly classified, described, packaged, marked and labeled, and are in proper condition for transportation
according to the applicable regulations of the DOT. Received subject to the rate agreement between shipper and carrier in effect on the date of shipment. 24 hr emergency contact 804-555-0199.
SHIPPER SIGNATURE / DATE
CARRIER SIGNATURE / PICKUP DATE
DELIVERY RECEIPT - to be completed by receiver
DATE
ARRIVED
DEPARTED
RECEIVED BY (PRINT)
SIGNATURE
EXCEPTIONS / NOTES
2026-W16 MANUAL   PAGE 007 OF 044

--- page 8 of 44 ---
FC FALLING CREEK PAINT CO.
Richmond, Virginia  |  Traffic 804-555-0142
STRAIGHT BILL OF LADING
Short form - Original - Not negotiable
SHIP FROM
Falling Creek Paint Co. - Richmond Plant & DC
2850 Commerce Rd
Richmond, VA 23224
SHIP TO
Falling Creek Paint Store 022
2205 Riverside Dr
Danville, VA 24540
BOL NO.
0718813
CARRIER
Piedmont & Western Dedicated
LOAD NO.
L61173
STOP
2 of 3
TRAILER
PW4827
SEAL
0092251
CARRIER PRO
D884190
BOL DATE
04/13/2026
DELIVER BY
04/13/2026
DELIVERY APPT
-
OUR ORDER
SO4410312
CUSTOMER PO
-
FREIGHT TERMS
Ppd
Collect
3rd
SPECIAL INSTRUCTIONS
None
HU QTY
TYPE
PKG QTY
PKG
WEIGHT LB
HM
COMMODITY DESCRIPTION
CLASS
3
PLT
108
CS
5,319
Interior latex, eggshell, 4/1 gal
2
PLT
72
PAIL
4,410
Interior latex flat, 5 gal pail
1
PLT
24
CS
477
Universal colorant, 6/1 qt
6
204
10,206
TOTALS   (weights are gross, pallets included)
This is to certify that the above named materials are properly classified, described, packaged, marked and labeled, and are in proper condition for transportation
according to the applicable regulations of the DOT. Received subject to the rate agreement between shipper and carrier in effect on the date of shipment. 24 hr emergency contact 804-555-0199.
SHIPPER SIGNATURE / DATE
CARRIER SIGNATURE / PICKUP DATE
DELIVERY RECEIPT - to be completed by receiver
DATE
ARRIVED
DEPARTED
RECEIVED BY (PRINT)
SIGNATURE
EXCEPTIONS / NOTES
2026-W16 MANUAL   PAGE 008 OF 044

--- page 9 of 44 ---
FC FALLING CREEK PAINT CO.
Richmond, Virginia  |  Traffic 804-555-0142
STRAIGHT BILL OF LADING
Short form - Original - Not negotiable
SHIP FROM
Falling Creek Paint Co. - Richmond Plant & DC
2850 Commerce Rd
Richmond, VA 23224
SHIP TO
Falling Creek Paint Store 013
1912 Wards Rd
Lynchburg, VA 24502
BOL NO.
0718814
CARRIER
Piedmont & Western Dedicated
LOAD NO.
L61173
STOP
3 of 3
TRAILER
PW4827
SEAL
0092251
CARRIER PRO
D884190
BOL DATE
04/13/2026
DELIVER BY
04/13/2026
DELIVERY APPT
-
OUR ORDER
SO4410313
CUSTOMER PO
-
FREIGHT TERMS
Ppd
Collect
3rd
SPECIAL INSTRUCTIONS
None
HU QTY
TYPE
PKG QTY
PKG
WEIGHT LB
HM
COMMODITY DESCRIPTION
CLASS
3
PLT
108
PAIL
6,615
Interior latex flat, 5 gal pail
1
PLT
30
CS
1,305
X
UN1263, Paint, 3, PG III, LTD QTY
Oil-based deck stain, semi-trans, 4/1 gal
1
PLT
60
CS
885
X
UN1950, Aerosols, 2.1, LTD QTY
Spray enamel, asst colors, 12/12 oz
5
198
8,805
TOTALS   (weights are gross, pallets included)
This is to certify that the above named materials are properly classified, described, packaged, marked and labeled, and are in proper condition for transportation
according to the applicable regulations of the DOT. Received subject to the rate agreement between shipper and carrier in effect on the date of shipment. 24 hr emergency contact 804-555-0199.
SHIPPER SIGNATURE / DATE
CARRIER SIGNATURE / PICKUP DATE
DELIVERY RECEIPT - to be completed by receiver
DATE
ARRIVED
DEPARTED
RECEIVED BY (PRINT)
SIGNATURE
EXCEPTIONS / NOTES
2026-W16 MANUAL   PAGE 009 OF 044

--- page 10 of 44 ---
FC FALLING CREEK PAINT CO.
Richmond, Virginia  |  Traffic 804-555-0142
STRAIGHT BILL OF LADING
Short form - Original - Not negotiable
SHIP FROM
Falling Creek Paint Co. - Richmond Plant & DC
2850 Commerce Rd
Richmond, VA 23224
SHIP TO
Augusta Paint & Decorating
1025 Greenville Ave
Staunton, VA 24401
BOL NO.
0718806
CARRIER
Blue Ridge Xpress Lines
LOAD NO.
-
STOP
-
TRAILER
-
SEAL
-
BLUE RIDGE XPRESS  PRO
BX-5590-21844
BOL DATE
04/13/2026
DELIVER BY
04/15/2026
DELIVERY APPT
-
OUR ORDER
SO4410298
CUSTOMER PO
4471
FREIGHT TERMS
Ppd
Collect
3rd
SPECIAL INSTRUCTIONS
None
HU QTY
TYPE
PKG QTY
PKG
WEIGHT LB
HM
COMMODITY DESCRIPTION
CLASS
2
PLT
48
PAIL
2,970
Interior latex flat, 5 gal pail
55
-
12
CTN
240
Paint sundries: roller covers, trays, tape
(on pallet with line above)
100
2
60
3,210
TOTALS   (weights are gross, pallets included)
This is to certify that the above named materials are properly classified, described, packaged, marked and labeled, and are in proper condition for transportation
according to the applicable regulations of the DOT. Received subject to the rate agreement between shipper and carrier in effect on the date of shipment. 24 hr emergency contact 804-555-0199.
SHIPPER SIGNATURE / DATE
CARRIER SIGNATURE / PICKUP DATE
LTL: see carrier delivery receipt for delivery date, times and signature.
2026-W16 MANUAL   PAGE 010 OF 044

--- page 11 of 44 ---
Blue Ridge Xpress Lines
Proof of Delivery
PRO BX-5590-21844
From
Falling Creek Paint Co. - Richmond Plant & DC
2850 Commerce Rd
Richmond, VA 23224
To
Augusta Paint & Decorating
1025 Greenville Ave
Staunton, VA 24401
Pickup date
04/13/2026
Shipper BOL
0718806
Customer ref
4471
Billing
PREPAID
Appointment
None
Units
Pcs
Commodity
Class
Weight (lb)
2
48 PAIL
Interior latex flat, 5 gal pail
55
-
12 CTN
Paint sundries: roller covers, trays, tape
100
2 pallets total
3,210
Accessorial services recorded by driver:
none
Received in good order except as noted
Date
In
Out
Name
Signature
Notes
Driver copy - image retained 18 months
2026-W16 MANUAL   PAGE 011 OF 044

--- page 12 of 44 ---
FC FALLING CREEK PAINT CO.
Richmond, Virginia  |  Traffic 804-555-0142
STRAIGHT BILL OF LADING
Short form - Original - Not negotiable
SHIP FROM
Falling Creek Paint Co. - Richmond Plant & DC
2850 Commerce Rd
Richmond, VA 23224
SHIP TO
Falling Creek Paint Co. - Salem DC
1460 Intervale Park Dr
Salem, VA 24153
BOL NO.
0718819
CARRIER
Falling Creek Paint Co. Private Fleet
LOAD NO.
L61180
STOP
1 of 1
TRAILER
FC5312
SEAL
0092260
PRIVATE FLEET - NO PRO
BOL DATE
04/14/2026
DELIVER BY
04/14/2026
DELIVERY APPT
-
OUR ORDER
TO90771
CUSTOMER PO
-
FREIGHT TERMS
Ppd
Collect
3rd
SPECIAL INSTRUCTIONS
None
HU QTY
TYPE
PKG QTY
PKG
WEIGHT LB
HM
COMMODITY DESCRIPTION
CLASS
9
PLT
324
CS
15,957
Interior latex, eggshell, 4/1 gal
8
PLT
288
PAIL
17,640
Interior latex flat, 5 gal pail
2
PLT
72
CS
3,114
X
UN1263, Paint, 3, PG III, LTD QTY
Alkyd enamel, gloss, 4/1 gal
3
PLT
60
CTN
1,335
Paint sundries: roller covers, trays, tape
22
744
38,046
TOTALS   (weights are gross, pallets included)
This is to certify that the above named materials are properly classified, described, packaged, marked and labeled, and are in proper condition for transportation
according to the applicable regulations of the DOT. Received subject to the rate agreement between shipper and carrier in effect on the date of shipment. 24 hr emergency contact 804-555-0199.
SHIPPER SIGNATURE / DATE
CARRIER SIGNATURE / PICKUP DATE
DELIVERY RECEIPT - to be completed by receiver
DATE
ARRIVED
DEPARTED
RECEIVED BY (PRINT)
SIGNATURE
EXCEPTIONS / NOTES
2026-W16 MANUAL   PAGE 012 OF 044

--- page 13 of 44 ---
Patapsco Solvents & Chemical
1701 Fairfield Dock Rd  -  Baltimore, MD 21226
UNIFORM STRAIGHT BILL OF LADING
SHIPPER
Patapsco Solvents & Chemical
1701 Fairfield Dock Rd
Baltimore, MD 21226
CONSIGNEE
Falling Creek Paint Co. - Bellwood Raw Materials Whse
8120 Reymet Spur Rd
North Chesterfield, VA 23237
B/L NUMBER
PSC-26-1140
DATE
04/13/2026
CARRIER
Piedmont & Western Truck Lines
FALLING CREEK P.O.
77-20425
FREIGHT
COLLECT
PIEDMONT & WESTERN LTL  PRO
0093318846
H.U.
PKGS
KIND
DESCRIPTION (HM = X)
WEIGHT LB
CLASS
1
4
DRUM
X UN1090, Acetone, 3, PG II
Acetone, tech grade, 55 gal drums
1,665
55
2
8
DRUM
X UN1268, Petroleum distillates, n.o.s., 3, PG III
Mineral spirits, 55 gal drums
3,290
55
3
12
TOTAL
4,955
Received in apparent good order, except as noted, the property described above, subject to the terms of the uniform straight bill of lading.
Hazardous materials properly classified, described, packaged, marked and labeled per 49 CFR. 24 hr emergency contact 443-555-0110.
Shipper
Driver / date picked up
2026-W16 MANUAL   PAGE 013 OF 044

--- page 14 of 44 ---
PIEDMONT & WESTERN TRUCK LINES
DELIVERY RECEIPT
PRO NUMBER
0093318846
SHIPPED
04/13/2026
TERMS
COLLECT
SHIPPER
Patapsco Solvents & Chemical
1701 Fairfield Dock Rd
Baltimore, MD 21226
CONSIGNEE
Falling Creek Paint Co. - Bellwood Raw Materials Whse
8120 Reymet Spur Rd
North Chesterfield, VA 23237
SHIPPER B/L
PSC-26-1140
PO / REF
PO77-20425
DELIVERY APPT
NONE
HU
PIECES
DESCRIPTION
CLASS
WEIGHT
1
4 DRUM
HM  UN1090, Acetone, 3, PG II
55
2
8 DRUM
HM  UN1268, Petroleum distillates, n.o.s., 3, PG III
55
3
TOTAL HANDLING UNITS
4,955 LB
SERVICES PERFORMED AT PICKUP / DELIVERY (driver marks)
Liftgate delivery
Liftgate pickup
Appt / notify
Inside delivery
Limited access
Residential
Sort & segregate
Redelivery
Hazmat
DELIVERED
ARRIVE
DEPART
PRINT NAME
SIGNATURE
EXCEPTIONS / REMARKS
Consignee: note shortage or damage before signing. Claims subject to carrier rules tariff.
2026-W16 MANUAL   PAGE 014 OF 044

--- page 15 of 44 ---
FC FALLING CREEK PAINT CO.
Richmond, Virginia  |  Traffic 804-555-0142
STRAIGHT BILL OF LADING
Short form - Original - Not negotiable
SHIP FROM
Falling Creek Paint Co. - Richmond Plant & DC
2850 Commerce Rd
Richmond, VA 23224
SHIP TO
Meherrin River Regional Schools - Maintenance Shop
105 Ruffin St
Emporia, VA 23847
BOL NO.
0718808
CARRIER
Tidewater Motor Freight
LOAD NO.
-
STOP
-
TRAILER
-
SEAL
-
TIDEWATER MOTOR FREIGHT  PRO
041 226851 2
BOL DATE
04/13/2026
DELIVER BY
04/15/2026
DELIVERY APPT
-
OUR ORDER
SO4410301
CUSTOMER PO
MRS-26-0933
FREIGHT TERMS
Ppd
Collect
3rd
SPECIAL INSTRUCTIONS
SCHOOL SITE. CHECK IN AT MAIN OFFICE. INSIDE DELIVERY TO PAINT ROOM.
HU QTY
TYPE
PKG QTY
PKG
WEIGHT LB
HM
COMMODITY DESCRIPTION
CLASS
1
PLT
24
CS
1,197
Interior latex semi-gloss, 4/1 gal
55
-
8
CTN
160
Roller frames & covers, trays
(on pallet with line above)
100
1
32
1,357
TOTALS   (weights are gross, pallets included)
This is to certify that the above named materials are properly classified, described, packaged, marked and labeled, and are in proper condition for transportation
according to the applicable regulations of the DOT. Received subject to the rate agreement between shipper and carrier in effect on the date of shipment. 24 hr emergency contact 804-555-0199.
SHIPPER SIGNATURE / DATE
CARRIER SIGNATURE / PICKUP DATE
LTL: see carrier delivery receipt for delivery date, times and signature.
2026-W16 MANUAL   PAGE 015 OF 044

--- page 16 of 44 ---
TIDEWATER MOTOR FREIGHT
DELIVERY RECEIPT
PRO NUMBER
041 226851 2
SHIPPED
04/13/2026
TERMS
PREPAID
SHIPPER
Falling Creek Paint Co. - Richmond Plant & DC
2850 Commerce Rd
Richmond, VA 23224
CONSIGNEE
Meherrin River Regional Schools - Maintenance Shop
105 Ruffin St
Emporia, VA 23847
SHIPPER B/L
0718808
PO / REF
MRS-26-0933
DELIVERY APPT
NONE
HU
PIECES
DESCRIPTION
CLASS
WEIGHT
1
24 CS
Interior latex semi-gloss, 4/1 gal
55
-
8 CTN
Roller frames & covers, trays
100
1
TOTAL HANDLING UNITS
1,357 LB
SERVICES PERFORMED AT PICKUP / DELIVERY (driver marks)
Liftgate delivery
Liftgate pickup
Appt / notify
Inside delivery
Limited access
Residential
Sort & segregate
Redelivery
Hazmat
DELIVERED
ARRIVE
DEPART
PRINT NAME
SIGNATURE
EXCEPTIONS / REMARKS
Consignee: note shortage or damage before signing. Claims subject to carrier rules tariff.
2026-W16 MANUAL   PAGE 016 OF 044

--- page 17 of 44 ---
North Shore Pigments Ltd.
145 Burlington St E, Hamilton, ON  L8L 4G8  CANADA
BILL OF LADING / CONNAISSEMENT
No. NSP 44721
SHIPPER / EXPEDITEUR
North Shore Pigments Ltd.
145 Burlington St E
Hamilton, ON L8L 4G8
CONSIGNEE / DESTINATAIRE
Falling Creek Paint Co. - Bellwood Raw Materials Whse
8120 Reymet Spur Rd
North Chesterfield, VA 23237
DATE (D-M-Y)
08-Apr-2026
CARRIER / TRANSPORTEUR
Great Lakes & Niagara Cartage
CUSTOMER PO
77-20390
FREIGHT / FRAIS
COLLECT - FOB Hamilton
GREAT LAKES & NIAGARA  PRO
GLN 6604127
PALLETS
PIECES
TYPE
DESCRIPTION
GROSS KG
CLASS
1
40
BAG
Iron oxide red, dry, 25 kg bags
1,020 kg
65
1
20
BAG
Phthalo blue, dry, 20 kg bags
412 kg
65
2
60
TOTAL
1,432 kg
Received in apparent good order, except as noted, the property described above, subject to the terms of the uniform straight bill of lading.
Shipper
Driver / date picked up
2026-W16 MANUAL   PAGE 017 OF 044

--- page 18 of 44 ---
Great Lakes & Niagara Cartage
Proof of Delivery
PRO GLN 6604127
From
North Shore Pigments Ltd.
145 Burlington St E
Hamilton, ON L8L 4G8
To
Falling Creek Paint Co. - Bellwood Raw Materials Whse
8120 Reymet Spur Rd
North Chesterfield, VA 23237
Pickup date
04/08/2026
Shipper BOL
NSP 44721
Customer ref
PO77-20390
Billing
COLLECT
Appointment
None
Units
Pcs
Commodity
Class
Weight (lb)
1
40 BAG
Iron oxide red, dry, 25 kg bags
65
1
20 BAG
Phthalo blue, dry, 20 kg bags
65
2 pallets total
3,160
Accessorial services recorded by driver:
none
Received in good order except as noted
Date
In
Out
Name
Signature
Notes
Driver copy - image retained 18 months
2026-W16 MANUAL   PAGE 018 OF 044

--- page 19 of 44 ---
FC FALLING CREEK PAINT CO.
Richmond, Virginia  |  Traffic 804-555-0142
STRAIGHT BILL OF LADING
Short form - Original - Not negotiable
SHIP FROM
Falling Creek Paint Co. - Richmond Plant & DC
2850 Commerce Rd
Richmond, VA 23224
SHIP TO
Rappahannock Building Supply
470 N Main St
Kilmarnock, VA 22482
BOL NO.
0718803
CARRIER
Tidewater Motor Freight
LOAD NO.
-
STOP
-
TRAILER
-
SEAL
-
BOL DATE
04/13/2026
DELIVER BY
04/16/2026
DELIVERY APPT
-
OUR ORDER
SO4410295
CUSTOMER PO
RBS 8806
FREIGHT TERMS
Ppd
Collect
3rd
SPECIAL INSTRUCTIONS
LIFTGATE REQUIRED.
HU QTY
TYPE
PKG QTY
PKG
WEIGHT LB
HM
COMMODITY DESCRIPTION
CLASS
1
PLT
36
CS
1,773
Exterior acrylic satin, 4/1 gal
55
1
PLT
20
PAIL
1,245
Exterior acrylic primer, 5 gal pail
55
2
56
3,018
TOTALS   (weights are gross, pallets included)
This is to certify that the above named materials are properly classified, described, packaged, marked and labeled, and are in proper condition for transportation
according to the applicable regulations of the DOT. Received subject to the rate agreement between shipper and carrier in effect on the date of shipment. 24 hr emergency contact 804-555-0199.
SHIPPER SIGNATURE / DATE
CARRIER SIGNATURE / PICKUP DATE
LTL: see carrier delivery receipt for delivery date, times and signature.
VOID
REPLACED BY 0718803-A
2026-W16 MANUAL   PAGE 019 OF 044

--- page 20 of 44 ---
FC FALLING CREEK PAINT CO.
Richmond, Virginia  |  Traffic 804-555-0142
STRAIGHT BILL OF LADING
Short form - Original - Not negotiable
CORRECTED BOL - REPLACES 0718803 ISSUED 04/13/2026
SHIP FROM
Falling Creek Paint Co. - Richmond Plant & DC
2850 Commerce Rd
Richmond, VA 23224
SHIP TO
Rappahannock Building Supply
470 N Main St
Kilmarnock, VA 22482
BOL NO.
0718803-A
CARRIER
Tidewater Motor Freight
LOAD NO.
-
STOP
-
TRAILER
-
SEAL
-
TIDEWATER MOTOR FREIGHT  PRO
041 226862 9
BOL DATE
04/13/2026
DELIVER BY
04/16/2026
DELIVERY APPT
-
OUR ORDER
SO4410295
CUSTOMER PO
RBS 8806
FREIGHT TERMS
Ppd
Collect
3rd
SPECIAL INSTRUCTIONS
LIFTGATE REQUIRED.
HU QTY
TYPE
PKG QTY
PKG
WEIGHT LB
HM
COMMODITY DESCRIPTION
CLASS
2
PLT
54
CS
2,682
Exterior acrylic satin, 4/1 gal
55
1
PLT
20
PAIL
1,245
Exterior acrylic primer, 5 gal pail
55
3
74
3,927
TOTALS   (weights are gross, pallets included)
This is to certify that the above named materials are properly classified, described, packaged, marked and labeled, and are in proper condition for transportation
according to the applicable regulations of the DOT. Received subject to the rate agreement between shipper and carrier in effect on the date of shipment. 24 hr emergency contact 804-555-0199.
SHIPPER SIGNATURE / DATE
CARRIER SIGNATURE / PICKUP DATE
LTL: see carrier delivery receipt for delivery date, times and signature.
2026-W16 MANUAL   PAGE 020 OF 044

--- page 21 of 44 ---
TIDEWATER MOTOR FREIGHT
DELIVERY RECEIPT
PRO NUMBER
041 226862 9
SHIPPED
04/13/2026
TERMS
PREPAID
SHIPPER
Falling Creek Paint Co. - Richmond Plant & DC
2850 Commerce Rd
Richmond, VA 23224
CONSIGNEE
Rappahannock Building Supply
470 N Main St
Kilmarnock, VA 22482
SHIPPER B/L
0718803-A
PO / REF
RBS 8806
DELIVERY APPT
NONE
HU
PIECES
DESCRIPTION
CLASS
WEIGHT
2
54 CS
Exterior acrylic satin, 4/1 gal
55
1
20 PAIL
Exterior acrylic primer, 5 gal pail
55
3
TOTAL HANDLING UNITS
3,927 LB
SERVICES PERFORMED AT PICKUP / DELIVERY (driver marks)
Liftgate delivery
Liftgate pickup
Appt / notify
Inside delivery
Limited access
Residential
Sort & segregate
Redelivery
Hazmat
DELIVERED
ARRIVE
DEPART
PRINT NAME
SIGNATURE
EXCEPTIONS / REMARKS
Consignee: note shortage or damage before signing. Claims subject to carrier rules tariff.
2026-W16 MANUAL   PAGE 021 OF 044

--- page 22 of 44 ---
FC FALLING CREEK PAINT CO.
Richmond, Virginia  |  Traffic 804-555-0142
STRAIGHT BILL OF LADING
Short form - Original - Not negotiable
SHIP FROM
Falling Creek Paint Co. - Richmond Plant & DC
2850 Commerce Rd
Richmond, VA 23224
SHIP TO
Pasquotank Marine & Paint
1309 Weeksville Rd
Elizabeth City, NC 27909
BOL NO.
0718805
CARRIER
Albemarle Freight System
LOAD NO.
-
STOP
-
TRAILER
-
SEAL
-
ALBEMARLE FREIGHT  PRO
771-40412-6
BOL DATE
04/13/2026
DELIVER BY
04/15/2026
DELIVERY APPT
-
OUR ORDER
SO4410297
CUSTOMER PO
PMP-1187
FREIGHT TERMS
Ppd
Collect
3rd
SPECIAL INSTRUCTIONS
LIFTGATE REQUIRED.
HU QTY
TYPE
PKG QTY
PKG
WEIGHT LB
HM
COMMODITY DESCRIPTION
CLASS
1
PLT
36
CS
1,341
X
UN1263, Paint, 3, PG II
Marine topside enamel, 4/1 gal
55
1
PLT
24
CS
765
X
UN1263, Paint related material, 3, PG II
Marine thinner, 4/1 gal
55
2
60
2,106
TOTALS   (weights are gross, pallets included)
This is to certify that the above named materials are properly classified, described, packaged, marked and labeled, and are in proper condition for transportation
according to the applicable regulations of the DOT. Received subject to the rate agreement between shipper and carrier in effect on the date of shipment. 24 hr emergency contact 804-555-0199.
SHIPPER SIGNATURE / DATE
CARRIER SIGNATURE / PICKUP DATE
LTL: see carrier delivery receipt for delivery date, times and signature.
2026-W16 MANUAL   PAGE 022 OF 044

--- page 23 of 44 ---
ALBEMARLE FREIGHT SYSTEM
Durham - Greensboro - Raleigh - Richmond - Norfolk
FREIGHT BILL / PRO NO.
771-40412-6
DELIVERY COPY
SHIPPER
Falling Creek Paint Co. - Richmond Plant & DC
2850 Commerce Rd
Richmond, VA 23224
CONSIGNEE
Pasquotank Marine & Paint
1309 Weeksville Rd
Elizabeth City, NC 27909
PICKED UP 04/13/2026    B/L 0718805    REF PMP-1187    CHARGES PREPAID
1 PLT 36 CS  HM  UN1263, Paint, 3, PG II
CL 55
1 PLT 24 CS  HM  UN1263, Paint related material, 3, PG II
CL 55
PIECES 2    WEIGHT 2,106 LB
SERVICE CODES: 
HAZ - HAZARDOUS MATERIALS
LFT - LIFTGATE AT DELIVERY
RDL - REDELIVERY
DATE DELIVERED
TIME IN
TIME OUT
RECEIVED BY - PRINT
SIGNATURE
SHORT / OVER / DAMAGED / NOTES
2026-W16 MANUAL   PAGE 023 OF 044

--- page 24 of 44 ---
COOSA VALLEY CARBONATES
3600 Quarry Rd, Sylacauga, AL 35150
BILL OF LADING
B/L # CVC118830
Ship date:
04/13/2026
Customer P.O.:
PO 77-20402
FCP load no.:
L61162
Carrier:
Chickahominy Transport Co.
Carrier pro no.:
26-10447
Trailer / seal:
CT2209 / 771820
Deliver by:
04/15/2026
Dock appt:
04/15/2026 07:00
Freight:
COLLECT
SHIPPED FROM:
Coosa Valley Carbonates
3600 Quarry Rd
Sylacauga, AL 35150
CONSIGNED TO:
Falling Creek Paint Co. - Bellwood Raw Materials Whse
8120 Reymet Spur Rd
North Chesterfield, VA 23237
PALLETS
PIECES
UNIT
DESCRIPTION OF ARTICLES
GROSS WT (LB)
22
22
BULK BAG
Calcium carbonate, ground, 2,000 lb bulk bags
44,770
22
22
TOTAL
44,770
Received in apparent good order, except as noted, the property described above, subject to the terms of the uniform straight bill of lading.
Shipper
Driver / date picked up
RECEIVED - FALLING CREEK PAINT CO. - BELLWOOD RM WAREHOUSE
DATE
TIME IN
TIME OUT
REC'D BY
NOTES
2026-W16 MANUAL   PAGE 024 OF 044

--- page 25 of 44 ---
Catawba Brush & Roller Co.
980 Linwood Mill Rd  -  Gastonia, NC 28052
UNIFORM STRAIGHT BILL OF LADING
SHIPPER
Catawba Brush & Roller Co.
980 Linwood Mill Rd
Gastonia, NC 28052
CONSIGNEE
Rivanna Paint Center - Seminole
3290 Seminole Trl
Charlottesville, VA 22911
B/L NUMBER
CB-77104
DATE
04/13/2026
CARRIER
Piedmont & Western Truck Lines
FALLING CREEK P.O.
77-20431
DEALER P.O.
RPC-5526
FREIGHT
THIRD PARTY
PIEDMONT & WESTERN LTL  PRO
0093318902
BILL FREIGHT TO:  Falling Creek Paint Co., Freight Payable, 2850 Commerce Rd, Richmond, VA 23224
H.U.
PKGS
KIND
DESCRIPTION (HM = X)
WEIGHT LB
CLASS
14 ctn
14
CTN
Brushes and roller covers, asst
Loose cartons, not palletized
308
100
14
14
TOTAL
308
Received in apparent good order, except as noted, the property described above, subject to the terms of the uniform straight bill of lading.
Shipper
Driver / date picked up
2026-W16 MANUAL   PAGE 025 OF 044

--- page 26 of 44 ---
PIEDMONT & WESTERN TRUCK LINES
DELIVERY RECEIPT
PRO NUMBER
0093318902
SHIPPED
04/13/2026
TERMS
THIRD PARTY
SHIPPER
Catawba Brush & Roller Co.
980 Linwood Mill Rd
Gastonia, NC 28052
CONSIGNEE
Rivanna Paint Center - Seminole
3290 Seminole Trl
Charlottesville, VA 22911
SHIPPER B/L
CB-77104
PO / REF
RPC-5526
DELIVERY APPT
NONE
HU
PIECES
DESCRIPTION
CLASS
WEIGHT
14
14 CTN
Brushes and roller covers, asst
100
14
TOTAL HANDLING UNITS
308 LB
SERVICES PERFORMED AT PICKUP / DELIVERY (driver marks)
Liftgate delivery
Liftgate pickup
Appt / notify
Inside delivery
Limited access
Residential
Sort & segregate
Redelivery
Hazmat
DELIVERED
ARRIVE
DEPART
PRINT NAME
SIGNATURE
EXCEPTIONS / REMARKS
Consignee: note shortage or damage before signing. Claims subject to carrier rules tariff.
2026-W16 MANUAL   PAGE 026 OF 044

--- page 27 of 44 ---
FC FALLING CREEK PAINT CO.
Richmond, Virginia  |  Traffic 804-555-0142
STRAIGHT BILL OF LADING
Short form - Original - Not negotiable
SHIP FROM
Falling Creek Paint Co. - Bellwood Raw Materials Whse
8120 Reymet Spur Rd
North Chesterfield, VA 23237
SHIP TO
Falling Creek Paint Co. - Richmond Plant & DC
2850 Commerce Rd
Richmond, VA 23224
BOL NO.
0718831
CARRIER
Falling Creek Paint Co. Private Fleet
LOAD NO.
L61188
STOP
1 of 1
TRAILER
FC4806
SEAL
0092266
PRIVATE FLEET - NO PRO
BOL DATE
04/15/2026
DELIVER BY
04/15/2026
DELIVERY APPT
-
OUR ORDER
TO90776
CUSTOMER PO
-
FREIGHT TERMS
Ppd
Collect
3rd
SPECIAL INSTRUCTIONS
None
HU QTY
TYPE
PKG QTY
PKG
WEIGHT LB
HM
COMMODITY DESCRIPTION
CLASS
10
PLT
40
DRUM
19,450
X
UN1866, Resin solution, 3, PG III
Alkyd resin solution, 55 gal drums
10
40
19,450
TOTALS   (weights are gross, pallets included)
This is to certify that the above named materials are properly classified, described, packaged, marked and labeled, and are in proper condition for transportation
according to the applicable regulations of the DOT. Received subject to the rate agreement between shipper and carrier in effect on the date of shipment. 24 hr emergency contact 804-555-0199.
SHIPPER SIGNATURE / DATE
CARRIER SIGNATURE / PICKUP DATE
DELIVERY RECEIPT - to be completed by receiver
DATE
ARRIVED
DEPARTED
RECEIVED BY (PRINT)
SIGNATURE
EXCEPTIONS / NOTES
2026-W16 MANUAL   PAGE 027 OF 044

--- page 28 of 44 ---
Haw River Specialty Chemical
1130 Plantation Dr  -  Burlington, NC 27215
UNIFORM STRAIGHT BILL OF LADING
SHIPPER
Haw River Specialty Chemical
1130 Plantation Dr
Burlington, NC 27215
CONSIGNEE
Falling Creek Paint Co. - Bellwood Raw Materials Whse
8120 Reymet Spur Rd
North Chesterfield, VA 23237
B/L NUMBER
HR-60952
DATE
04/13/2026
CARRIER
Albemarle Freight System
FALLING CREEK P.O.
77-20427
FREIGHT
PREPAID
ALBEMARLE FREIGHT  PRO
771-40420-9
H.U.
PKGS
KIND
DESCRIPTION (HM = X)
WEIGHT LB
CLASS
2
8
DRUM
X UN2672, Ammonia solution, 8, PG III
Aqua ammonia 26 Be, 55 gal drums
3,570
70
1
4
DRUM
Defoamer, mineral oil type, 55 gal drums
1,825
60
3
12
TOTAL
5,395
Received in apparent good order, except as noted, the property described above, subject to the terms of the uniform straight bill of lading.
Hazardous materials properly classified, described, packaged, marked and labeled per 49 CFR. 24 hr emergency contact 336-555-0177.
Shipper
Driver / date picked up
2026-W16 MANUAL   PAGE 028 OF 044

--- page 29 of 44 ---
ALBEMARLE FREIGHT SYSTEM
Durham - Greensboro - Raleigh - Richmond - Norfolk
FREIGHT BILL / PRO NO.
771-40420-9
DELIVERY COPY
SHIPPER
Haw River Specialty Chemical
1130 Plantation Dr
Burlington, NC 27215
CONSIGNEE
Falling Creek Paint Co. - Bellwood Raw Materials Whse
8120 Reymet Spur Rd
North Chesterfield, VA 23237
PICKED UP 04/14/2026    B/L HR-60952    REF PO77-20427    CHARGES PREPAID
2 PLT 8 DRUM  HM  UN2672, Ammonia solution, 8, PG III
CL 70
1 PLT 4 DRUM  Defoamer, mineral oil type, 55 gal drums
CL 60
PIECES 3    WEIGHT 5,395 LB
SERVICE CODES: 
HAZ - HAZARDOUS MATERIALS
DATE DELIVERED
TIME IN
TIME OUT
RECEIVED BY - PRINT
SIGNATURE
SHORT / OVER / DAMAGED / NOTES
2026-W16 MANUAL   PAGE 029 OF 044

--- page 30 of 44 ---
HARBOR TITANIUM PRODUCTS
1450 Hull Yard St, Baltimore, MD 21230
BILL OF LADING
B/L # HT 2604-0719
Ship date:
04/16/2026
Customer P.O.:
PO 77-20411
FCP load no.:
L61190
Carrier:
Chickahominy Transport Co.
Carrier pro no.:
26-10463
Trailer / seal:
CT2231 / 771846
Deliver by:
04/16/2026
Dock appt:
04/16/2026 13:00
Freight:
COLLECT
SHIPPED FROM:
Harbor Titanium Products - Locust Pt Whse
1450 Hull Yard St
Baltimore, MD 21230
CONSIGNED TO:
Falling Creek Paint Co. - Bellwood Raw Materials Whse
8120 Reymet Spur Rd
North Chesterfield, VA 23237
PALLETS
PIECES
UNIT
DESCRIPTION OF ARTICLES
GROSS WT (LB)
19
760
BAG
Titanium dioxide, rutile, 25 kg bags
42,750
19
760
TOTAL
42,750
Received in apparent good order, except as noted, the property described above, subject to the terms of the uniform straight bill of lading.
Shipper
Driver / date picked up
RECEIVED - FALLING CREEK PAINT CO. - BELLWOOD RM WAREHOUSE
DATE
TIME IN
TIME OUT
REC'D BY
NOTES
2026-W16 MANUAL   PAGE 030 OF 044

--- page 31 of 44 ---
FC FALLING CREEK PAINT CO.
Richmond, Virginia  |  Traffic 804-555-0142
STRAIGHT BILL OF LADING
Short form - Original - Not negotiable
SHIP FROM
Falling Creek Paint Co. - Richmond Plant & DC
2850 Commerce Rd
Richmond, VA 23224
SHIP TO
Valley Growers Cooperative - Central Warehouse
2415 Acorn Dr
Harrisonburg, VA 22802
BOL NO.
0718826
CARRIER
Piedmont & Western Truck Lines
LOAD NO.
-
STOP
-
TRAILER
-
SEAL
-
PIEDMONT & WESTERN LTL  PRO
0093318915
BOL DATE
04/15/2026
DELIVER BY
04/17/2026
DELIVERY APPT
-
OUR ORDER
SO4410320
CUSTOMER PO
VG 114086
FREIGHT TERMS
Ppd
Collect
3rd
SPECIAL INSTRUCTIONS
None
HU QTY
TYPE
PKG QTY
PKG
WEIGHT LB
HM
COMMODITY DESCRIPTION
CLASS
1
PLT
36
PAIL
2,205
Exterior latex, white, 5 gal pail
55
1
PLT
36
PAIL
1,917
X
UN1263, Paint, 3, PG III
Barn & fence paint, oil-based, red, 5 gal pail
55
2
72
4,122
TOTALS   (weights are gross, pallets included)
This is to certify that the above named materials are properly classified, described, packaged, marked and labeled, and are in proper condition for transportation
according to the applicable regulations of the DOT. Received subject to the rate agreement between shipper and carrier in effect on the date of shipment. 24 hr emergency contact 804-555-0199.
SHIPPER SIGNATURE / DATE
CARRIER SIGNATURE / PICKUP DATE
LTL: see carrier delivery receipt for delivery date, times and signature.
2026-W16 MANUAL   PAGE 031 OF 044

--- page 32 of 44 ---
PIEDMONT & WESTERN TRUCK LINES
DELIVERY RECEIPT
PRO NUMBER
0093318915
SHIPPED
04/15/2026
TERMS
COLLECT
SHIPPER
Falling Creek Paint Co. - Richmond Plant & DC
2850 Commerce Rd
Richmond, VA 23224
CONSIGNEE
Valley Growers Cooperative - Central Warehouse
2415 Acorn Dr
Harrisonburg, VA 22802
SHIPPER B/L
0718826
PO / REF
VG 114086
DELIVERY APPT
NONE
HU
PIECES
DESCRIPTION
CLASS
WEIGHT
1
36 PAIL
Exterior latex, white, 5 gal pail
55
1
36 PAIL
HM  UN1263, Paint, 3, PG III
55
2
TOTAL HANDLING UNITS
4,122 LB
SERVICES PERFORMED AT PICKUP / DELIVERY (driver marks)
Liftgate delivery
Liftgate pickup
Appt / notify
Inside delivery
Limited access
Residential
Sort & segregate
Redelivery
Hazmat
DELIVERED
ARRIVE
DEPART
PRINT NAME
SIGNATURE
EXCEPTIONS / REMARKS
Consignee: note shortage or damage before signing. Claims subject to carrier rules tariff.
2026-W16 MANUAL   PAGE 032 OF 044

--- page 33 of 44 ---
FC FALLING CREEK PAINT CO.
Richmond, Virginia  |  Traffic 804-555-0142
STRAIGHT BILL OF LADING
Short form - Original - Not negotiable
SHIP FROM
Falling Creek Paint Co. - Richmond Plant & DC
2850 Commerce Rd
Richmond, VA 23224
SHIP TO
Blackwater Painting Contractors LLC
2218 Plank Rd
Farmville, VA 23901
BOL NO.
0718822
CARRIER
Blue Ridge Xpress Lines
LOAD NO.
-
STOP
-
TRAILER
-
SEAL
-
BLUE RIDGE XPRESS  PRO
BX-5590-21902
BOL DATE
04/14/2026
DELIVER BY
04/16/2026
DELIVERY APPT
-
OUR ORDER
SO4410316
CUSTOMER PO
VERBAL
FREIGHT TERMS
Ppd
Collect
3rd
SPECIAL INSTRUCTIONS
HOME ADDRESS - RESIDENTIAL. LIFTGATE. CALL FOR APPT.
HU QTY
TYPE
PKG QTY
PKG
WEIGHT LB
HM
COMMODITY DESCRIPTION
CLASS
1
PLT
30
PAIL
1,845
Exterior acrylic flat, 5 gal pail
55
1
30
1,845
TOTALS   (weights are gross, pallets included)
This is to certify that the above named materials are properly classified, described, packaged, marked and labeled, and are in proper condition for transportation
according to the applicable regulations of the DOT. Received subject to the rate agreement between shipper and carrier in effect on the date of shipment. 24 hr emergency contact 804-555-0199.
SHIPPER SIGNATURE / DATE
CARRIER SIGNATURE / PICKUP DATE
LTL: see carrier delivery receipt for delivery date, times and signature.
2026-W16 MANUAL   PAGE 033 OF 044

--- page 34 of 44 ---
Blue Ridge Xpress Lines
Proof of Delivery
PRO BX-5590-21902
From
Falling Creek Paint Co. - Richmond Plant & DC
2850 Commerce Rd
Richmond, VA 23224
To
Blackwater Painting Contractors LLC
2218 Plank Rd
Farmville, VA 23901
Pickup date
04/14/2026
Shipper BOL
0718822
Customer ref
VERBAL
Billing
PREPAID
Appointment
04/16/2026 13:00
Units
Pcs
Commodity
Class
Weight (lb)
1
30 PAIL
Exterior acrylic flat, 5 gal pail
55
1 pallets total
1,845
Accessorial services recorded by driver:
RES residential delivery [X]   LGD liftgate at delivery [X]   NOT notify / appointment [X]
Received in good order except as noted
Date
In
Out
Name
Signature
Notes
Driver copy - image retained 18 months
2026-W16 MANUAL   PAGE 034 OF 044

--- page 35 of 44 ---
FC FALLING CREEK PAINT CO.
Richmond, Virginia  |  Traffic 804-555-0142
STRAIGHT BILL OF LADING
Short form - Original - Not negotiable
SHIP FROM
Falling Creek Paint Co. - Richmond Plant & DC
2850 Commerce Rd
Richmond, VA 23224
SHIP TO
Lynnhaven Decorating Center
2744 Virginia Beach Blvd
Virginia Beach, VA 23452
BOL NO.
0718825
CARRIER
Tidewater Motor Freight
LOAD NO.
-
STOP
-
TRAILER
-
SEAL
-
TIDEWATER MOTOR FREIGHT  PRO
041 226907 1
BOL DATE
04/15/2026
DELIVER BY
04/16/2026
DELIVERY APPT
-
OUR ORDER
SO4410319
CUSTOMER PO
LDC-30992
FREIGHT TERMS
Ppd
Collect
3rd
SPECIAL INSTRUCTIONS
None
HU QTY
TYPE
PKG QTY
PKG
WEIGHT LB
HM
COMMODITY DESCRIPTION
CLASS
1
PLT
36
CS
1,773
Interior latex, eggshell, 4/1 gal
55
2
PLT
40
CTN
890
Paint sundries: roller covers, trays, tape
100
3
76
2,663
TOTALS   (weights are gross, pallets included)
This is to certify that the above named materials are properly classified, described, packaged, marked and labeled, and are in proper condition for transportation
according to the applicable regulations of the DOT. Received subject to the rate agreement between shipper and carrier in effect on the date of shipment. 24 hr emergency contact 804-555-0199.
SHIPPER SIGNATURE / DATE
CARRIER SIGNATURE / PICKUP DATE
LTL: see carrier delivery receipt for delivery date, times and signature.
2026-W16 MANUAL   PAGE 035 OF 044

--- page 36 of 44 ---
TIDEWATER MOTOR FREIGHT
DELIVERY RECEIPT
PRO NUMBER
041 226907 1
SHIPPED
04/15/2026
TERMS
PREPAID
SHIPPER
Falling Creek Paint Co. - Richmond Plant & DC
2850 Commerce Rd
Richmond, VA 23224
CONSIGNEE
Lynnhaven Decorating Center
2744 Virginia Beach Blvd
Virginia Beach, VA 23452
SHIPPER B/L
0718825
PO / REF
LDC-30992
DELIVERY APPT
NONE
HU
PIECES
DESCRIPTION
CLASS
WEIGHT
1
36 CS
Interior latex, eggshell, 4/1 gal
55
2
40 CTN
Paint sundries: roller covers, trays, tape
100
3
TOTAL HANDLING UNITS
2,663 LB
SERVICES PERFORMED AT PICKUP / DELIVERY (driver marks)
Liftgate delivery
Liftgate pickup
Appt / notify
Inside delivery
Limited access
Residential
Sort & segregate
Redelivery
Hazmat
DELIVERED
ARRIVE
DEPART
PRINT NAME
SIGNATURE
EXCEPTIONS / REMARKS
Consignee: note shortage or damage before signing. Claims subject to carrier rules tariff.
2026-W16 MANUAL   PAGE 036 OF 044

--- page 37 of 44 ---
FC FALLING CREEK PAINT CO.
Richmond, Virginia  |  Traffic 804-555-0142
STRAIGHT BILL OF LADING
Short form - Original - Not negotiable
SHIP FROM
Falling Creek Paint Co. - Richmond Plant & DC
2850 Commerce Rd
Richmond, VA 23224
SHIP TO
Falling Creek Paint Co. - Garner DC
515 Waterfield Commerce Ct
Garner, NC 27529
BOL NO.
0718833
CARRIER
Falling Creek Paint Co. Private Fleet
LOAD NO.
L61192
STOP
1 of 1
TRAILER
FC5318
SEAL
0092271
PRIVATE FLEET - NO PRO
BOL DATE
04/16/2026
DELIVER BY
04/16/2026
DELIVERY APPT
-
OUR ORDER
TO90779
CUSTOMER PO
-
FREIGHT TERMS
Ppd
Collect
3rd
SPECIAL INSTRUCTIONS
None
HU QTY
TYPE
PKG QTY
PKG
WEIGHT LB
HM
COMMODITY DESCRIPTION
CLASS
10
PLT
360
CS
17,730
Interior latex, eggshell, 4/1 gal
7
PLT
252
PAIL
15,435
Interior latex flat, 5 gal pail
4
PLT
360
CS
5,220
X
UN1950, Aerosols, 2.1, LTD QTY
Spray enamel, asst colors, 12/12 oz
1
PLT
36
CS
693
Universal colorant, 6/1 qt
2
PLT
44
CTN
970
Paint sundries: roller covers, trays, tape
24
1,052
40,048
TOTALS   (weights are gross, pallets included)
This is to certify that the above named materials are properly classified, described, packaged, marked and labeled, and are in proper condition for transportation

… (the rest is in the original file)
```
