# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-08-10\_Sandoval\_Q2\_returns\_notes.eml

[Open the file](inputs/2026-08-10_Sandoval_Q2_returns_notes.eml) · email, 2 KB

```
From: Angela Sandoval <asandoval@gulfmaineboatyards.coop>
To: Silvia Moore <smoore@gulfmaineboatyards.coop>
Date: Mon, 10 Aug 2026 15:42:00 -0400
Subject: Q2 returns are all in: notes for whoever loads them

Silvia,

All eight returns are in. Six are on the ER-2 form in one workbook. Duane sent
the two Sheepscot yards as a single export from his stores system.

Member changes
- Medomak Boat Company (F06) left the co-op on March 31. Q1 was its last return.
- Owls Head Lamination (F07) became Penobscot Hull & Deck on June 1. The legal
  name is now Penobscot Hull & Deck, Inc. Same owners, address and contact. DEP
  moved the license to the new name as A-0815-71-F-T. Limits did not change.
- Presumpscot Skiff Company joined April 1 as F09. Intake form attached.

Corrections to Q1 (2026Q1)
- Marvin Bergstrom, F07: 4420 iso resin, hand lay-up, should be 26 drums, not 22.
  Four drums in the annex were missed.
- Duane Adams, F05: propane should be 1,240 gal, not 2,140. Digits swapped.

Reading the Sheepscot export
- WIS is Wiscasset (F04), BBY is Boothbay (F05).
- ISSUE is stock going out to a job. RETURN is stock coming back, shown negative.
- BILL is a utility bill or fuel delivery. SHIP is waste leaving the yard.
- GA gallon, PL pail, DR drum, QT quart, CY cubic yard.
- Duane says every figure is measured.

Things I asked about
- Wiscasset opened a second spray bay in April. That is why the topside paint,
  primer and heating oil are all up on last year.
- 4190, GX-220, Eco-Slip and ReNu-Solv are new to us this quarter. The supplier
  SDS pages are in one PDF.

I only asked about what jumped out at me, so there may be other swings I have
not chased.

Angela

Angela Sandoval
Member Services, Gulf of Maine Boatyard Cooperative
207-555-0112
```

## DB-01\_Data\_Standard\_rev3.docx

[Open the file](inputs/DB-01_Data_Standard_rev3.docx) · Word document, 39 KB

#### DB-01 Data Standard, Yard Environmental Database

Revision 3. In force from the 2026Q1 load. Owner: Silvia Moore.

##### 1. Files and records

1.1 One workbook per quarter, saved as yard_env_db\_\[quarter\].xlsx. Start from the last closed quarter, keep every sheet and column, and update the version line in README.

1.2 A quarter is written 2026Q2. Calendar quarters only.

1.3 Each use table holds one row per yard, quarter and item. In Material_Use the method is part of the key, so resin used two ways is two rows. In Waste_Out the disposition is part of the key.

1.4 REC_ID runs on from the last number in its table. Numbers are never reused.

1.5 SOURCE_REF is RET-\[quarter\]-\[yard\] for a return, whatever file it came in, and EML-\[date\] for a correction sent by email. LOAD_DATE is the day you load.

##### 2. Quantities

2.1 Enter QTY_REP and UNIT_REP as the yard reported them, using the codes in Unit_Conv. The shaded formula columns do the conversion. Copy the formulas down and do not paste values over them.

2.2 Load use, not purchases. If a yard gives stock counts, use is opening stock plus received less closing stock. If a yard sends store transactions, net returns to stores against issues and total the quarter.

2.3 All VOC and HAP in coatings, adhesives and solvents is taken as emitted. Solvent shipped as waste is recorded in Waste_Out and is not credited against emissions.

##### 3. Methods

3.1 Assign METH_ID from what the yard says it did, using SHOP_TERMS in the Method sheet. Coatings, epoxies, solvents and catalyst are always COAT.

##### 4. Materials

4.1 Every material is in the Material sheet before any use of it is loaded. New materials take the next number in their class prefix (RS, PY, GC, EP, CT, SV, CA).

4.2 Styrene, MMA and HAP content: use the supplier's certified or stated value if the SDS has one. If it gives only a range, use the top of the range.

4.3 VOC_LB_GAL is VOC as supplied, not the "less water and exempt solvents" figure. For resins and gelcoats leave it at 0, because the VOC formula already picks up styrene and MMA.

4.4 Conversions: specific gravity x 8.345 = lb/gal, to two decimals. g/L / 119.83 = lb/gal, to three decimals.

4.5 SDS_DATE is the revision date on the sheet. FIRST_QTR is the first quarter of use in the co-op.

##### 5. Yards

5.1 FAC_ID belongs to the site and never changes. When a yard is renamed, change the name fields and put the old name and date in NOTE.

5.2 A yard that leaves becomes INACTIVE with LAST_QTR filled. Its history stays. It drops off Rolling_12.

5.3 A new yard takes the next FAC_ID and goes on Rolling_12 straight away. Until it has four quarters the sheet shows its tons to date with status PARTIAL and no percentages.

##### 6. QA flags

Every row from 2026Q1 on is tested. Where more than one flag applies, list them in the order below with a semicolon between.

| **Flag** | **When**                                                                                                                                                                                                                   |
|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| EST      | The yard marked the figure as estimated.                                                                                                                                                                                   |
| VAR      | The yard's total for that item in the quarter is more than 50% above or below its total in the same quarter of the previous year. Compare standard quantities (QTY_LB or QTY_STD), all methods together, ACTIVE rows only. |
| NEW      | The yard has no record of that item in the same quarter of the previous year.                                                                                                                                              |
| REV      | The row replaces an earlier one.                                                                                                                                                                                           |
| OK       | None of the above.                                                                                                                                                                                                         |

A VAR row gets a NOTE with the percentage change and the reason the yard gave. If no reason was given, write QUERY in the NOTE and repeat the question in the Load_Log comment. VAR rows are loaded as reported.

2025 rows carry BASE because there was no earlier year to test against.

##### 7. Corrections

7.1 Never type over a loaded row. Set the old row to SUPERSEDED, add a new row for the same quarter with the corrected figure, flag it REV plus any other flag that applies, and name the old REC_ID in NOTE.

7.2 Each correction, and each change to an existing Facility, Material or factor entry, gets a line in Revision_Log. New yards and new materials do not.

7.3 Factors change once a year, with the fourth-quarter load.

##### 8. Closing a quarter

8.1 Move the Rolling_12 window to the four quarters ending with the one just loaded.

8.2 Status is OVER above 100% of any limit and WATCH from 80%.

8.3 Load_Log gets one row per return. N_MAT, N_EN and N_WST count the rows loaded from it, and N_VAR, N_NEW and N_EST count the rows carrying each flag. Replacement rows are not counted.

## New\_product\_SDS\_extracts\_2026Q2.pdf

[Open the file](inputs/New_product_SDS_extracts_2026Q2.pdf) · PDF, 9 KB

```
--- page 1 of 4 ---
NORCREST RESINS
SAFETY DATA SHEET
Norcrest 4190 Ultra-Low Styrene DCPD Resin
SDS no. NR-4190-03    Revision date 2026-02-10    Extract: sections 1, 3, 9 and 15
SECTION 1. Identification
Product use
Open mold laminating resin, unsaturated polyester
Supplier
Norcrest Resins, Inc., Toledo, Ohio
Packaging
Drum, 500 lb net. Pail, 50 lb net. Tote, 2,300 lb net.
SECTION 3. Composition / information on ingredients
Component
CAS no.
% by weight
Unsaturated polyester resin
Trade secret
70 - 75
Styrene, monomer
100-42-5
25 - 30
SECTION 9. Physical and chemical properties
Appearance
Pink, thixotropic liquid
Odor
Pungent, styrene
Specific gravity (25 °C)
1.09
Flash point
31 °C (88 °F), closed cup
Viscosity
450 - 600 cP
Boiling point
145 °C (styrene)
Solubility in water
Negligible
SECTION 15. Regulatory information
SARA 313: styrene (100-42-5).
Clean Air Act Sec. 112 hazardous air pollutants: styrene.
TSCA: all components listed or exempt.

--- page 2 of 4 ---
CORBEL COMPOSITES
SAFETY DATA SHEET
Corbel GX-220 Low-HAP Gelcoat (all colors)
SDS no. CC-220G    Revision date 2025-11-19    Extract: sections 1, 3, 9 and 15
SECTION 1. Identification
Product use
Marine exterior gelcoat
Supplier
Corbel Composites Corp., Erie, Pennsylvania
Packaging
Pail, 55 lb net.
SECTION 3. Composition / information on ingredients
Component
CAS no.
% by weight
Iso/NPG polyester resin
Trade secret
35 - 50
Styrene
100-42-5
25 - 35
Methyl methacrylate
80-62-6
1 - 5
Titanium dioxide and pigments
Mixture
10 - 25
Talc
14807-96-6
5 - 10
SECTION 9. Physical and chemical properties
Appearance
Pigmented, thixotropic liquid
Odor
Styrene
Specific gravity (25 °C)
1.28
Flash point
30 °C (86 °F), closed cup
Viscosity
16,000 - 20,000 cP
Solubility in water
Negligible
SECTION 15. Regulatory information
SARA 313: styrene, methyl methacrylate.
Supplier HAP certification for 40 CFR 63 Subpart VVVV (boat manufacturing): styrene 31.2% by weight, methyl
methacrylate 3.5% by weight, no other organic HAP at or above reporting level.
TSCA: all components listed.

--- page 3 of 4 ---
TIDEMARK COATINGS
SAFETY DATA SHEET
Eco-Slip Copper-Free Antifouling, all colors
SDS no. TM-5510    Revision date 2026-01-22    Extract: sections 1, 3, 9 and 15
SECTION 1. Identification
Product use
Waterborne antifouling paint for recreational vessels
Supplier
Tidemark Coatings Company, New Bedford, Massachusetts
Packaging
1 US gal can. 5 US gal pail.
SECTION 3. Composition / information on ingredients
Component
CAS no.
% by weight
Water
7732-18-5
30
Acrylic copolymer emulsion solids
Trade secret
20 - 30
Zinc oxide
1314-13-2
15 - 25
Tralopyril
122454-29-9
3 - 6
Dipropylene glycol n-butyl ether
29911-28-2
5 - 10
SECTION 9. Physical and chemical properties
Appearance
Pigmented liquid
Odor
Mild
Specific gravity (25 °C)
1.35
Flash point
> 93 °C (200 °F)
VOC, as supplied
88 g/L
VOC, less water and exempt solvents
148 g/L
Solubility in water
Dispersible
SECTION 15. Regulatory information
SARA 313: zinc compounds.
Clean Air Act Sec. 112 hazardous air pollutants: none.
FIFRA: registered antifouling pesticide. See product label.

--- page 4 of 4 ---
POLAR RIDGE CHEMICAL
SAFETY DATA SHEET
ReNu-Solv 40 Resin Cleaner
SDS no. PRC-0940    Revision date 2025-12-04    Extract: sections 1, 3, 9 and 15
SECTION 1. Identification
Product use
Tool and gun cleaner for uncured polyester and vinyl ester resin
Supplier
Polar Ridge Chemical LLC, Nashua, New Hampshire
Packaging
Pail, 5 US gal, 46 lb net. Drum, 55 US gal, 505 lb net.
SECTION 3. Composition / information on ingredients
Component
CAS no.
% by weight
Propylene carbonate
108-32-7
60
Dipropylene glycol methyl ether
34590-94-8
40
SECTION 9. Physical and chemical properties
Appearance
Clear, colorless liquid
Odor
Faint ether
Specific gravity (25 °C)
1.10
Flash point
85 °C (185 °F), closed cup
VOC, as supplied
440 g/L
VOC, less water and exempt solvents
978 g/L
Solubility in water
Partial
SECTION 15. Regulatory information
SARA 313: none.
Clean Air Act Sec. 112 hazardous air pollutants: none. Propylene-series glycol ethers are not listed.
Propylene carbonate is excluded from the federal definition of VOC, 40 CFR 51.100(s).
```

## Presumpscot\_member\_intake\_M-1.docx

[Open the file](inputs/Presumpscot_member_intake_M-1.docx) · Word document, 37 KB

#### Gulf of Maine Boatyard Cooperative

New Member Intake, Form M-1 (environmental section)

| **Member no. assigned**   | F09                                                                                                      |
|---------------------------|----------------------------------------------------------------------------------------------------------|
| **Trading name**          | Presumpscot Skiff Company                                                                                |
| **Legal name**            | Presumpscot Skiff Company, LLC                                                                           |
| **Street address**        | 35 Millbrook Drive                                                                                       |
| **Town, county**          | Westbrook, Cumberland County                                                                             |
| **Environmental contact** | Eric Griffin, shop manager, 207-555-0148                                                                 |
| **Employees**             | 11                                                                                                       |
| **NAICS**                 | 336612                                                                                                   |
| **Member since**          | April 1, 2026. First quarterly return: 2026Q2                                                            |
| **What the yard does**    | Builds 14 to 19 ft open fiberglass skiffs, about 60 a year. New construction only, no storage or repair. |

##### Air license

| **License no.**                       | A-1163-71-A-N                                       |
|---------------------------------------|-----------------------------------------------------|
| **Issued**                            | April 14, 2026                                      |
| **Limits, any 12 consecutive months** | Styrene 2.0 tons. Total HAP 2.5 tons. VOC 3.0 tons. |

##### Processes and utilities

| **Lamination**   | Open mold. One FIT chopper gun for skins, some hand lay-up at stringers and transom. |
|------------------|--------------------------------------------------------------------------------------|
| **Gelcoat**      | Non-atomized flow tip. No HVLP gun on site.                                          |
| **Cleaning**     | ReNu-Solv 40. The shop does not use acetone.                                         |
| **Primary heat** | Natural gas unit heaters                                                             |
| **Electricity**  | Central Maine Power, one meter                                                       |
| **Waste**        | FRP trim to landfill by roll-off. Spent solvent by licensed hauler.                  |

Completed by Eric Griffin, May 6, 2026. Checked by Angela Sandoval, May 8, 2026.

## Q2-2026\_yard\_returns.xlsx

[Open the file](inputs/Q2-2026_yard_returns.xlsx) · Excel workbook, 17 KB

**Sheet: Fore River**

| Gulf of Maine Boatyard Cooperative |   |   |   |   |
|---|---|---|---|---|
| Quarterly Environmental Return   Form ER-2 |   |   |   |   |
| Yard | Fore River Boat Works |   | Prepared by | Noah Nakamura |
| Member no. | F01 |   | Date | 2026-07-14 |
| Quarter | April 1 to June 30, 2026 (2026Q2) |   |   |   |
| Section A. Materials used |   |   |   |   |
| Product | How applied | Used | Unit | M/E |
| Norcrest 4110 | FIT chopper gun | 11200 | lb | M |
| Norcrest 4110 | Hand lay-up | 5600 | lb | M |
| VE-80 skin coat | Hand lay-up | 5 | drums | M |
| Norcrest 4190 (trial) | FIT chopper gun | 3000 | lb | M |
| 9200 white | Air-assist gelcoat gun | 1480 | lb | M |
| Bond-Fair | Putty | 14 | pails | M |
| 545 primer | Sprayed | 22 | gal | M |
| Regatta topside | Sprayed | 16 | gal | M |
| Acetone | Gun and tool cleaning | 3.5 | drums | M |
| MEKP | Catalyst | 330 | lb | M |
| Section B. Energy |   |   |   |   |
| Source | Record | Used | Unit | M/E |
| Electricity | CMP bills | 61400 | kWh | M |
| Natural gas | meter, ccf | 1310 | ccf | M |
| Diesel, yard equipment | fill log | 140 | gal | E |
| Section C. Waste and recyclables shipped |   |   |   |   |
| Waste | Where it went | Quantity | Unit | M/E |
| Spent acetone | Licensed hauler | 2 | drums | M |
| FRP scrap | Landfill | 2.6 | tons | M |
| Section D. Remarks |   |   |   |   |
| Hull 214 was laid up with 4190 as a trial. Hulls 212 and 213 finished with 4110 as usual. |   |   |   |   |
| Diesel is from the fill log, no tickets. |   |   |   |   |
| M = measured (tickets, bills, counts). E = estimated. |   |   |   |   |

**Sheet: Cousins Narrows**

| Gulf of Maine Boatyard Cooperative |   |   |   |   |
|---|---|---|---|---|
| Quarterly Environmental Return   Form ER-2 |   |   |   |   |
| Yard | Cousins Narrows Yacht Yard |   | Prepared by | Walter Zhou |
| Member no. | F02 |   | Date | 2026-07-20 |
| Quarter | April 1 to June 30, 2026 (2026Q2) |   |   |   |
| Section A. Materials used |   |   |   |   |
| Product | How applied | Used | Unit | M/E |
| CopperGuard | Rolled | 96 | gal | M |
| Tidemark Eco-Slip | Rolled | 24 | gal | M |
| HardShell | Rolled | 38 | gal | M |
| Regatta topside | Sprayed | 21 | gal | M |
| No. 9 varnish | Brush | 17 | gal | M |
| R-4 reducer | Mixed and gun cleaning | 9 | gal | M |
| Epoxy part A | Repairs | 14 | gal | M |
| Epoxy part B | Repairs | 3 | gal | M |
| Acetone | Wipe-down | 20 | gal | E |
| Mineral spirits | Brush cleaning | 11 | gal | M |
| Section B. Energy |   |   |   |   |
| Source | Record | Used | Unit | M/E |
| Electricity | CMP bills | 18900 | kWh | M |
| Heating oil | delivery tickets | 410 | gal | M |
| Propane | delivery tickets | 95 | gal | M |
| Diesel, travel lift | fill log | 260 | gal | E |
| Section C. Waste and recyclables shipped |   |   |   |   |
| Waste | Where it went | Quantity | Unit | M/E |
| Shrink wrap | Film recycler | 5800 | lb | M |
| Sanding dust | Landfill, special waste | 0.5 | cu yd | E |
| Wash-pad solids | Landfill, special waste | 4 | drums | M |
| Used oil | Oil recycler | 310 | gal | M |
| Section D. Remarks |   |   |   |   |
| Eco-Slip went on 11 boats whose owners asked for copper-free. |   |   |   |   |
| Acetone, diesel and sanding dust are estimates. |   |   |   |   |
| M = measured (tickets, bills, counts). E = estimated. |   |   |   |   |

**Sheet: Quahog Bay**

| Gulf of Maine Boatyard Cooperative |   |   |   |   |
|---|---|---|---|---|
| Quarterly Environmental Return   Form ER-2 |   |   |   |   |
| Yard | Quahog Bay Composites |   | Prepared by | Julie Jenkins |
| Member no. | F03 |   | Date | 2026-07-09 |
| Quarter | April 1 to June 30, 2026 (2026Q2) |   |   |   |
| Section A. Materials used |   |   |   |   |
| Product | How applied | Used | Unit | M/E |
| Corbel CV-411 | Infusion | 4490 | kg | M |
| VE-80 | Wet lay-up, vac-bagged after roll-out | 5 | drums | M |
| 9250 colors | HVLP cup gun | 330 | lb | M |
| Corbel GX-220 | FIT gelcoat tip | 495 | lb | M |
| Bond-Fair | Putty | 6 | pails | M |
| Acetone | Tool cleaning | 20 | gal | M |
| ReNu-Solv 40 | Tool cleaning | 30 | gal | M |
| 545 primer | Sprayed | 12 | gal | M |
| MEKP | Catalyst | 66 | kg | M |
| Section B. Energy |   |   |   |   |
| Source | Record | Used | Unit | M/E |
| Electricity bought from grid | CMP bills | 38200 | kWh | M |
| Solar used on site (exports not included) | inverter log | 21450 | kWh | M |
| Propane | delivery tickets | 1150 | gal | M |
| Section C. Waste and recyclables shipped |   |   |   |   |
| Waste | Where it went | Quantity | Unit | M/E |
| Spent solvent | Licensed hauler | 1 | drums | M |
| FRP trim and bagging film | Landfill | 3.5 | cu yd | E |
| Section D. Remarks |   |   |   |   |
| Tool cleaning moved from acetone to ReNu-Solv in April. |   |   |   |   |
| GX-220 has taken over most of the color gelcoat work. We run it through the FIT tip. |   |   |   |   |
| CV-411 and MEKP now come in metric packs, so those are in kg. |   |   |   |   |
| M = measured (tickets, bills, counts). E = estimated. |   |   |   |   |

**Sheet: Penobscot H&amp;D**

| Gulf of Maine Boatyard Cooperative |   |   |   |   |
|---|---|---|---|---|
| Quarterly Environmental Return   Form ER-2 |   |   |   |   |
| Yard | Penobscot Hull &amp; Deck (was Owls Head Lamination) |   | Prepared by | Marvin Bergstrom |
| Member no. | F07 |   | Date | 2026-07-22 |
| Quarter | April 1 to June 30, 2026 (2026Q2) |   |   |   |
| Section A. Materials used |   |   |   |   |
| Product | How applied | Used | Unit | M/E |
| 4165 DCPD | Flow coater | 6500 | lb | M |
| 4190 | Flow coater | 13500 | lb | M |
| 4420 iso | Bucket and roller | 27 | drums | M |
| VE-80 | Bucket and roller, skin coats | 12 | drums | M |
| 9200 white | Gelcoat gun | 3250 | lb | M |
| 9250 colors | Gelcoat gun | 1120 | lb | M |
| TG-10 mold gelcoat | Gelcoat gun | 4 | pails | M |
| Bond-Fair | Putty | 38 | pails | M |
| Acetone | Gun and tool cleaning | 7 | drums | M |
| 202 dewaxer | Mold prep | 10 | gal | M |
| 545 primer | Sprayed | 35 | gal | M |
| MEKP | Catalyst | 760 | lb | M |
| Section B. Energy |   |   |   |   |
| Source | Record | Used | Unit | M/E |
| Electricity | CMP bills | 104800 | kWh | M |
| Heating oil | delivery tickets | 2240 | gal | M |
| Propane, forklifts and oven | cylinder count | 480 | gal | M |
| Section C. Waste and recyclables shipped |   |   |   |   |
| Waste | Where it went | Quantity | Unit | M/E |
| Spent acetone | Licensed hauler | 5 | drums | M |
| FRP trim and scrap | Landfill, scale tickets | 7.8 | tons | M |
| Section D. Remarks |   |   |   |   |
| 4190 replaced most of the 4165 on the flow coater from mid-April. |   |   |   |   |
| TG-10 was for the new 28 ft hull mold. |   |   |   |   |
| I sent Angela a correction to our Q1 iso resin separately. |   |   |   |   |
| M = measured (tickets, bills, counts). E = estimated. |   |   |   |   |

**Sheet: Eggemoggin**

| Gulf of Maine Boatyard Cooperative |   |   |   |   |
|---|---|---|---|---|
| Quarterly Environmental Return   Form ER-2 |   |   |   |   |
| Yard | Eggemoggin Yacht Services |   | Prepared by | Igor Pierce |
| Member no. | F08 |   | Date | 2026-07-17 |
| Quarter | April 1 to June 30, 2026 (2026Q2) |   |   |   |
| Section A. Materials used |   |   |   |   |
| Product | How applied | Used | Unit | M/E |
| 105-L resin | Cold molding | 88 | gal | M |
| 206-L hardener | Cold molding | 19 | gal | M |
| Varnish No. 9 | Brush | 92 | qt | M |
| Regatta | Sprayed | 29 | gal | M |
| 545 primer | Sprayed | 18 | gal | M |
| R-4 thinner | Gun cleaning | 7 | gal | M |
| CopperGuard | Rolled | 47 | gal | M |
| Alcohol | Epoxy clean-up | 16 | gal | M |
| Section B. Energy |   |   |   |   |
| Source | Record | Used | Unit | M/E |
| Electricity | Versant bills | 22700 | kWh | M |
| Wood pellets, 40 lb bags | bag count | 96 | bags | M |
| Propane | delivery tickets | 60 | gal | M |
| Diesel, launch and lift | fill log | 85 | gal | E |
| Section C. Waste and recyclables shipped |   |   |   |   |
| Waste | Where it went | Quantity | Unit | M/E |
| Clean wood offcuts | Given away for firewood | 6 | cu yd | E |
| Shrink wrap | Film recycler | 1450 | lb | M |
| Waste paint and thinner | Licensed hauler | 0.5 | drums | M |
| Section D. Remarks |   |   |   |   |
| Propane heater in the paint shed came out in March and a heat pump went in. |   |   |   |   |
| Varnish is counted in quarts. |   |   |   |   |
| M = measured (tickets, bills, counts). E = estimated. |   |   |   |   |

**Sheet: Presumpscot**

| Gulf of Maine Boatyard Cooperative |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Quarterly Environmental Return   Form ER-2 |   |   |   |   |   |   |
| Yard | Presumpscot Skiff Company |   | Prepared by | Eric Griffin |   |   |
| Member no. | F09 |   | Date | 2026-07-28 |   |   |
| Quarter | April 1 to June 30, 2026 (2026Q2) |   |   |   |   |   |
| Section A. Materials used |   |   |   |   |   |   |
| Product | How applied | Opening stock | Received | Closing stock | Unit | M/E |
| Norcrest 4190 | FIT chopper | 0 | 9500 | 1700 | lb | M |
| Norcrest 4110 | Rolled by hand | 800 | 1000 | 650 | lb | M |
| 9200 white | Gelcoat flow tip | 150 | 825 | 255 | lb | M |
| Bond-Fair putty | Putty | 2 | 4 | 3 | pails | M |
| ReNu-Solv 40 | Tool cleaning | 0 | 30 | 5 | gal | M |
| MEKP | Catalyst | 40 | 160 | 50 | lb | M |
| Section B. Energy |   |   |   |   |   |   |
| Source | Record | Used | Unit | M/E |   |   |
| Electricity | CMP bills | 14950 | kWh | M |   |   |
| Natural gas | bills, therms | 365 | therms | M |   |   |
| Section C. Waste and recyclables shipped |   |   |   |   |   |   |
| Waste | Where it went | Quantity | Unit | M/E |   |   |
| FRP trim | Landfill | 4 | cu yd | E |   |   |
| Section D. Remarks |   |   |   |   |   |   |
| First return. Materials were counted on the morning of April 1 and at close on June 30. |   |   |   |   |   |   |
| No spent solvent shipped this quarter. First pickup is booked for September. |   |   |   |   |   |   |
| M = measured (tickets, bills, counts). E = estimated. |   |   |   |   |   |   |

## Sheepscot\_stores\_export\_2026Q2.csv

[Open the file](inputs/Sheepscot_stores_export_2026Q2.csv) · CSV table, 6 KB

| TXN\_NO | DATE | SITE | ITEM\_NO | DESCRIPTION | USE\_CODE | QTY | UOM | TXN |
|---|---|---|---|---|---|---|---|---|
| 260418 | 2026-04-01 | WIS | 40332 | 545 EPOXY PRIMER | SPRAY BAY | 6 | GA | ISSUE |
| 260421 | 2026-04-01 | WIS | 40628 | ACETONE TECH | WIPEDOWN | 9 | GA | ISSUE |
| 260424 | 2026-04-01 | WIS | 40739 | SHRINK WRAP | FILM RECYCLER | 2580 | LB | SHIP |
| 260427 | 2026-04-02 | BBY | 40554 | 4110 GP RESIN | REPAIR-ROLLER | 9 | GA | ISSUE |
| 260430 | 2026-04-02 | WIS | 40258 | COPPERGUARD ABLATIVE | BOTTOM PAINT | 17 | GA | ISSUE |
| 260433 | 2026-04-03 | BBY | 40554 | 4110 GP RESIN | REPAIR-ROLLER | 10 | GA | ISSUE |
| 260436 | 2026-04-07 | BBY | 40813 | USED OIL | OIL RECYCLER | 80 | GA | SHIP |
| 260439 | 2026-04-08 | WIS | 40258 | COPPERGUARD ABLATIVE | BOTTOM PAINT | 17 | GA | ISSUE |
| 260442 | 2026-04-08 | WIS | 40295 | REGATTA TOPSIDE | SPRAY BAY | 7 | GA | ISSUE |
| 260445 | 2026-04-08 | WIS | 40702 | DENATURED ALCOHOL | WIPEDOWN | 2 | GA | ISSUE |
| 260448 | 2026-04-09 | BBY | 40665 | MINERAL SPIRITS | BRUSH CLEAN | 4 | GA | ISSUE |
| 260451 | 2026-04-09 | WIS | 40332 | 545 EPOXY PRIMER | SPRAY BAY | 8 | GA | ISSUE |
| 260454 | 2026-04-09 | WIS | 40406 | R-4 REDUCER | SPRAY BAY | 5 | GA | ISSUE |
| 260457 | 2026-04-09 | WIS | 40591 | 4420 ISO RESIN | REPAIR-ROLLER | 120 | LB | ISSUE |
| 260460 | 2026-04-13 | BBY | 40628 | ACETONE TECH | WIPEDOWN | 5 | GA | ISSUE |
| 260463 | 2026-04-14 | BBY | 40369 | SPAR VARNISH NO 9 | BRIGHTWORK | 12 | QT | ISSUE |
| 260466 | 2026-04-15 | BBY | 40480 | AQUAGUARD WB | BOTTOM PAINT | 8 | GA | ISSUE |
| 260469 | 2026-04-15 | BBY | 40665 | MINERAL SPIRITS | BRUSH CLEAN | 2 | GA | ISSUE |
| 260472 | 2026-04-15 | WIS | 40702 | DENATURED ALCOHOL | WIPEDOWN | 4 | GA | ISSUE |
| 260475 | 2026-04-16 | BBY | 40258 | COPPERGUARD ABLATIVE | BOTTOM PAINT | 7 | GA | ISSUE |
| 260478 | 2026-04-16 | BBY | 40258 | COPPERGUARD ABLATIVE | BOTTOM PAINT | 5 | GA | ISSUE |
| 260481 | 2026-04-17 | WIS | 40295 | REGATTA TOPSIDE | SPRAY BAY | 8 | GA | ISSUE |
| 260484 | 2026-04-17 | WIS | 40591 | 4420 ISO RESIN | REPAIR-ROLLER | 100 | LB | ISSUE |
| 260487 | 2026-04-20 | BBY | 40739 | SHRINK WRAP | FILM RECYCLER | 1300 | LB | SHIP |
| 260490 | 2026-04-20 | WIS | 40813 | USED OIL | OIL RECYCLER | 195 | GA | SHIP |
| 260493 | 2026-04-21 | BBY | 40628 | ACETONE TECH | WIPEDOWN | 3 | GA | ISSUE |
| 260496 | 2026-04-23 | BBY | 40258 | COPPERGUARD ABLATIVE | BOTTOM PAINT | 5 | GA | ISSUE |
| 260499 | 2026-04-23 | BBY | 40480 | AQUAGUARD WB | BOTTOM PAINT | 5 | GA | ISSUE |
| 260502 | 2026-04-27 | WIS | 40628 | ACETONE TECH | WIPEDOWN | 13 | GA | ISSUE |
| 260505 | 2026-04-29 | WIS | 40258 | COPPERGUARD ABLATIVE | BOTTOM PAINT | 16 | GA | ISSUE |
| 260508 | 2026-04-30 | BBY | 40110 | DIESEL DYED-LIFTS | DELIVERY | 36 | GA | BILL |
| 260511 | 2026-04-30 | BBY | 40147 | ELECTRIC CMP | UTILITY | 4133 | KWH | BILL |
| 260514 | 2026-04-30 | BBY | 40184 | PROPANE | DELIVERY | 305 | GA | BILL |
| 260517 | 2026-04-30 | BBY | 40369 | SPAR VARNISH NO 9 | BRIGHTWORK | 9 | QT | ISSUE |
| 260520 | 2026-04-30 | WIS | 40110 | DIESEL DYED-LIFTS | DELIVERY | 92 | GA | BILL |
| 260523 | 2026-04-30 | WIS | 40147 | ELECTRIC CMP | UTILITY | 9486 | KWH | BILL |
| 260526 | 2026-04-30 | WIS | 40221 | NO 2 OIL | DELIVERY | 508 | GA | BILL |
| 260529 | 2026-05-05 | BBY | 40443 | OUTDRIVE SPRAY | BOTTOM PAINT | 4 | GA | ISSUE |
| 260532 | 2026-05-06 | BBY | 40739 | SHRINK WRAP | FILM RECYCLER | 1155 | LB | SHIP |
| 260535 | 2026-05-06 | WIS | 40258 | COPPERGUARD ABLATIVE | BOTTOM PAINT | 19 | GA | ISSUE |
| 260538 | 2026-05-07 | BBY | 40665 | MINERAL SPIRITS | BRUSH CLEAN | 3 | GA | ISSUE |
| 260541 | 2026-05-08 | WIS | 40295 | REGATTA TOPSIDE | SPRAY BAY | 11 | GA | ISSUE |
| 260544 | 2026-05-08 | WIS | 40517 | PATCH GEL WAXED | REPAIR-BRUSH | 3 | PL | ISSUE |
| 260547 | 2026-05-11 | WIS | 40332 | 545 EPOXY PRIMER | SPRAY BAY | 6 | GA | ISSUE |
| 260550 | 2026-05-13 | BBY | 40258 | COPPERGUARD ABLATIVE | BOTTOM PAINT | 9 | GA | ISSUE |
| 260553 | 2026-05-14 | WIS | 40591 | 4420 ISO RESIN | REPAIR-ROLLER | 80 | LB | ISSUE |
| 260556 | 2026-05-15 | BBY | 40369 | SPAR VARNISH NO 9 | BRIGHTWORK | 12 | QT | ISSUE |
| 260559 | 2026-05-18 | WIS | 40258 | COPPERGUARD ABLATIVE | BOTTOM PAINT | 17 | GA | ISSUE |
| 260562 | 2026-05-18 | WIS | 40739 | SHRINK WRAP | FILM RECYCLER | 1960 | LB | SHIP |
| 260565 | 2026-05-21 | BBY | 40258 | COPPERGUARD ABLATIVE | BOTTOM PAINT | 6 | GA | ISSUE |
| 260568 | 2026-05-22 | WIS | 40258 | COPPERGUARD ABLATIVE | BOTTOM PAINT | 19 | GA | ISSUE |
| 260571 | 2026-05-22 | WIS | 40702 | DENATURED ALCOHOL | WIPEDOWN | 3 | GA | ISSUE |
| 260574 | 2026-05-25 | BBY | 40258 | COPPERGUARD ABLATIVE | BOTTOM PAINT | 5 | GA | ISSUE |
| 260577 | 2026-05-26 | WIS | 40406 | R-4 REDUCER | SPRAY BAY | 3 | GA | ISSUE |
| 260580 | 2026-05-28 | BBY | 40480 | AQUAGUARD WB | BOTTOM PAINT | 9 | GA | ISSUE |
| 260583 | 2026-05-28 | BBY | 40554 | 4110 GP RESIN | REPAIR-ROLLER | 8 | GA | ISSUE |
| 260586 | 2026-05-28 | WIS | 40628 | ACETONE TECH | WIPEDOWN | 10 | GA | ISSUE |
| 260589 | 2026-05-29 | BBY | 40110 | DIESEL DYED-LIFTS | DELIVERY | 54 | GA | BILL |
| 260592 | 2026-05-29 | BBY | 40147 | ELECTRIC CMP | UTILITY | 3559 | KWH | BILL |

… (36 more rows in the original file)

## yard\_env\_db\_2026Q1.xlsx

[Open the file](inputs/yard_env_db_2026Q1.xlsx) · Excel workbook, 129 KB

**Sheet: README**

| Yard environmental database |   |
|---|---|
| Owner | Gulf of Maine Boatyard Cooperative, Environmental Services |
| Version | 2026Q1, closed 2026-05-11 |
| Rules | DB-01 Data Standard, rev. 3 |
| Facility | One row per member yard. |
| Material | Resins, gelcoats, coatings, solvents and other process materials, from supplier SDS. |
| Method | Application methods and emission equation terms. UEF in lb styrene per ton of material: at or under 33% styrene, 2000 x MULT x A\_LO x STYRENE\_WT; above 33%, 2000 x MULT x (A\_HI x STYRENE\_WT - B\_HI). |
| Energy\_Factor | Energy content and greenhouse gas factors. AR5 GWPs (CH4 28, N2O 265). Biogenic CO2 from wood is held in its own column. |
| Waste\_Stream | Waste streams and bulk densities. |
| Unit\_Conv | Reported unit to standard unit. |
| Material\_Use | One row per yard, quarter, material and method. Shaded columns are formulas. |
| Energy\_Use | One row per yard, quarter and energy source. Shaded columns are formulas. |
| Waste\_Out | One row per yard, quarter, waste stream and disposition. Shaded column is a formula. |
| Rolling\_12 | 12-month totals against license limits, active yards. |
| Load\_Log | One row per return loaded. |
| Revision\_Log | Every change to something already in the database. |
| License limits | Short tons in any 12 consecutive months, from each yard's Maine DEP air emission license. Blank means no limit. |

**Sheet: Facility**

| FAC\_ID | FAC\_NAME | COMPANY | STREET | TOWN | COUNTY | TYPE | NAICS | EMPLOYEES | LICENSE\_NO | LIM\_STYRENE\_TPY | LIM\_HAP\_TPY | LIM\_VOC\_TPY | PRIMARY\_HEAT | CONTACT | FIRST\_QTR |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F01 | Fore River Boat Works | Fore River Boat Works, Inc. | 88 Wharf Extension | South Portland | Cumberland | BUILD-FRP | 336612 | 34 | A-0871-71-C-R | 3.6 | 4.5 | 5 | Natural gas | Noah Nakamura | 2025Q1 |
| F02 | Cousins Narrows Yacht Yard | Cousins Narrows Yacht Yard, LLC | 14 Landing Road | Yarmouth | Cumberland | REPAIR | 811490 | 19 |   |   |   |   | No. 2 oil | Walter Zhou | 2025Q1 |
| F03 | Quahog Bay Composites | Quahog Bay Composites, Inc. | 231 Ledge Road | Harpswell | Cumberland | BUILD-FRP | 336612 | 22 | A-0934-71-B-A | 1.5 | 2 | 3 | Propane | Julie Jenkins | 2025Q1 |
| F04 | Sheepscot Marine - Wiscasset | Sheepscot Marine Corp. | 5 Ferry Road | Wiscasset | Lincoln | REPAIR | 811490 | 27 | A-0702-71-D-R |   | 1 | 3 | No. 2 oil | Duane Adams | 2025Q1 |
| F05 | Sheepscot Marine - Boothbay | Sheepscot Marine Corp. | 62 Commercial Pier | Boothbay Harbor | Lincoln | REPAIR | 811490 | 15 |   |   |   |   | Propane | Duane Adams | 2025Q1 |
| F06 | Medomak Boat Company | Medomak Boat Company | 9 Storer Lane | Waldoboro | Lincoln | BUILD-FRP | 336612 | 8 | A-0988-71-A-N | 1.5 | 2 | 3 | No. 2 oil | Yard office | 2025Q1 |
| F07 | Owls Head Lamination | Owls Head Lamination, Inc. | 400 Airport Spur | Rockland | Knox | BUILD-FRP | 336612 | 46 | A-0815-71-E-M | 6 | 7.5 | 8 | No. 2 oil | Marvin Bergstrom | 2025Q1 |
| F08 | Eggemoggin Yacht Services | Eggemoggin Yacht Services, LLC | 17 Reach Road | Brooklin | Hancock | BUILD-WOOD | 336612 | 24 |   |   |   |   | Wood pellets | Igor Pierce | 2025Q1 |

… (more columns in the original file)

**Sheet: Material**

| MAT\_ID | CLASS | SUPPLIER | PRODUCT | ALIASES | DENS\_LB\_GAL | STYRENE\_WT | MMA\_WT | OTHER\_HAP\_WT | OTHER\_HAP\_NAME | VOC\_LB\_GAL | DRUM\_LB | PAIL\_LB | SDS\_DATE | FIRST\_QTR | NOTE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RS-01 | RESIN | Norcrest Resins | 4110 Ortho Laminating Resin | 4110; GP resin | 9.15 | 0.38 | 0 | 0 |   | 0 | 500 | 50 | 2023-04-18 | 2025Q1 |   |
| RS-02 | RESIN | Norcrest Resins | 4165 DCPD Laminating Resin | 4165; DCPD | 9.12 | 0.33 | 0 | 0 |   | 0 | 500 | 50 | 2023-04-18 | 2025Q1 |   |
| RS-03 | RESIN | Norcrest Resins | 4420 Isophthalic Resin | 4420; iso resin | 9.05 | 0.43 | 0 | 0 |   | 0 | 500 | 50 | 2022-11-02 | 2025Q1 |   |
| RS-04 | RESIN | Norcrest Resins | VE-80 Vinyl Ester | VE-80; VE skin coat | 8.75 | 0.45 | 0 | 0 |   | 0 | 450 | 45 | 2024-01-15 | 2025Q1 |   |
| RS-05 | RESIN | Corbel Composites | CV-411 Infusion Vinyl Ester | 411; CV411 | 8.68 | 0.47 | 0 | 0 |   | 0 | 450 |   | 2023-09-07 | 2025Q1 |   |
| RS-06 | RESIN | Corbel Composites | T-30 Tooling Resin | T-30 | 10.1 | 0.3 | 0 | 0 |   | 0 | 550 | 55 | 2021-06-22 | 2025Q1 | Filled resin. No use since 2025Q3. |
| PY-01 | PUTTY | Corbel Composites | Bond-Fair Structural Putty | Bond-Fair; bonding putty | 9.6 | 0.18 | 0 | 0 |   | 0 |   | 48 | 2022-03-30 | 2025Q1 | Always load as HAND. |
| GC-01 | GELCOAT | Norcrest Resins | 9200 White Iso/NPG Gelcoat | 9200 white; GC white | 10.8 | 0.32 | 0.04 | 0 |   | 0 | 550 | 54 | 2023-08-11 | 2025Q1 |   |
| GC-02 | GELCOAT | Norcrest Resins | 9250 Hull Colors Gelcoat | 9250; color gelcoat | 10.6 | 0.34 | 0.05 | 0 |   | 0 | 540 | 53 | 2023-08-11 | 2025Q1 | All colors one entry. |
| GC-03 | GELCOAT | Corbel Composites | TG-10 Tooling Gelcoat | TG-10; mold gelcoat | 9.9 | 0.42 | 0 | 0 |   | 0 |   | 50 | 2021-06-22 | 2025Q1 |   |
| GC-04 | GELCOAT | Norcrest Resins | Patch Gel, waxed | patch gel | 10.4 | 0.35 | 0.03 | 0 |   | 0 |   | 52 | 2020-10-05 | 2025Q1 | SDS is over five years old; ask supplier at next renewal. |
| EP-01 | EPOXY | Larkhaven Adhesives | 105-L Epoxy Resin | epoxy part A | 9.6 | 0 | 0 | 0 |   | 0.08 |   | 48 | 2022-05-19 | 2025Q1 |   |
| EP-02 | EPOXY | Larkhaven Adhesives | 206-L Slow Hardener | epoxy part B | 8.4 | 0 | 0 | 0 |   | 0.35 |   |   | 2022-05-19 | 2025Q1 |   |
| CT-01 | COATING | Tidemark Coatings | CopperGuard Ablative Antifouling | CopperGuard; ablative | 15.2 | 0 | 0 | 0.095 | xylenes, ethylbenzene | 3.34 |   |   | 2023-02-27 | 2025Q1 |   |
| CT-02 | COATING | Tidemark Coatings | HardShell Epoxy Antifouling | HardShell | 17.1 | 0 | 0 | 0.11 | xylenes, ethylbenzene | 3.28 |   |   | 2023-02-27 | 2025Q1 |   |
| CT-03 | COATING | Beaudry Marine Finishes | Regatta Topside Urethane | Regatta; topside | 9.7 | 0 | 0 | 0.06 | xylenes, HDI | 3.5 |   |   | 2024-06-03 | 2025Q1 | Base and converter as mixed. |
| CT-04 | COATING | Beaudry Marine Finishes | Bilge &amp; Locker Enamel | bilge enamel | 9.9 | 0 | 0 | 0.03 | xylenes | 3.2 |   |   | 2021-12-14 | 2025Q1 |   |
| CT-05 | COATING | Beaudry Marine Finishes | 545 Epoxy Primer | 545; epoxy primer | 11.6 | 0 | 0 | 0.08 | xylenes, MIBK | 2.8 |   |   | 2024-06-03 | 2025Q1 | As mixed. |
| CT-06 | COATING | Beaudry Marine Finishes | Spar Varnish No. 9 | No. 9; varnish | 7.5 | 0 | 0 | 0.01 | ethylbenzene | 3.7 |   |   | 2022-08-25 | 2025Q1 |   |
| CT-07 | COATING | Beaudry Marine Finishes | R-4 Urethane Reducer | R-4; reducer; thinner | 7.35 | 0 | 0 | 0.22 | xylenes, toluene | 7.35 |   |   | 2024-06-03 | 2025Q1 |   |
| CT-08 | COATING | Tidemark Coatings | Outdrive Antifouling Spray | outdrive spray | 8.1 | 0 | 0 | 0.15 | xylenes, toluene | 5.1 |   |   | 2020-03-11 | 2025Q1 | Aerosol cans converted to gal by yard. |
| CT-09 | COATING | Tidemark Coatings | AquaGuard Waterborne Antifouling | AquaGuard; WB bottom paint | 13.4 | 0 | 0 | 0 |   | 1.15 |   |   | 2023-02-27 | 2025Q1 | VOC is as supplied. |
| SV-01 | SOLVENT | Polar Ridge Chemical | Acetone, technical | acetone | 6.6 | 0 | 0 | 0 |   | 0 | 363 | 33 | 2023-01-09 | 2025Q1 | VOC-exempt (40 CFR 51.100(s)) and not a HAP. Track usage only. |
| SV-02 | SOLVENT | Polar Ridge Chemical | Mineral Spirits, odorless | mineral spirits | 6.4 | 0 | 0 | 0 |   | 6.4 |   | 32 | 2023-01-09 | 2025Q1 |   |
| SV-03 | SOLVENT | Polar Ridge Chemical | Denatured Alcohol | alcohol; DNA | 6.65 | 0 | 0 | 0.04 | methanol | 6.65 |   | 33 | 2023-01-09 | 2025Q1 |   |
| SV-04 | SOLVENT | Beaudry Marine Finishes | 202 Dewaxer | 202; dewax | 6.7 | 0 | 0 | 0.18 | toluene, xylenes | 6.7 |   |   | 2024-06-03 | 2025Q1 |   |
| CA-01 | CATALYST | Norcrest Resins | MEKP-9 Initiator | MEKP; catalyst | 9.2 | 0 | 0 | 0 |   | 0 |   | 40 | 2022-11-02 | 2025Q1 | Consumed in cure; usage only. |

**Sheet: Method**

| METH\_ID | NAME | SHOP\_TERMS | A\_LO | A\_HI | B\_HI | MULT | MMA\_FRAC | SOURCE |
|---|---|---|---|---|---|---|---|---|
| HAND | Manual resin application | bucket and roller; brush; hand lay-up; squeegee; brushed gelcoat; putty | 0.126 | 0.286 | 0.0529 | 1 | 0.75 | UEF, manual |
| VBAG | Manual lay-up, vacuum bagged after roll-out | vac-bag; bagged; wet-preg under film | 0.126 | 0.286 | 0.0529 | 0.8 | 0.75 | UEF, manual x 0.8 (covered cure after roll-out) |
| FIT | Mechanical resin, non-atomized | FIT gun; fluid impingement; flow coater; pressure-fed roller; FIT chopper | 0.107 | 0.157 | 0.0165 | 1 | 0.75 | UEF, mechanical non-atomized |
| ATOM | Mechanical resin, atomized | air-assist airless chopper; conventional spray-up | 0.169 | 0.714 | 0.18 | 1 | 0.75 | UEF, mechanical atomized |
| GCSPR | Gelcoat, atomized spray | HVLP; cup gun; gelcoat gun; air-assist gelcoat | 0.445 | 1.0365 | 0.195 | 1 | 0.75 | UEF, gelcoat atomized |
| GCNA | Gelcoat, non-atomized | FIT gelcoat tip; gelcoat flow tip | 0.185 | 0.4506 | 0.0505 | 1 | 0.75 | UEF, gelcoat non-atomized |
| INF | Closed mold / vacuum infusion | infusion; VARTM; light RTM; SCRIMP | 0.03 | 0.03 | 0 | 1 | 0.03 | AP-42 sec. 4.4, closed molding, upper end 1-3% of monomer |
| COAT | Coatings, adhesives, solvents, catalyst | brush, roll or spray paint; wipe-down; gun cleaning; epoxy | 0 | 0 | 0 | 1 | 0 | Mass balance: all VOC and HAP assumed emitted |

**Sheet: Energy\_Factor**

| EN\_ID | NAME | STD\_UNIT | MMBTU\_PER\_UNIT | KG\_CO2\_PER\_MMBTU | G\_CH4\_PER\_MMBTU | G\_N2O\_PER\_MMBTU | KG\_CO2E\_PER\_UNIT | KG\_CO2BIO\_PER\_UNIT | FACTOR\_SET | SOURCE |
|---|---|---|---|---|---|---|---|---|---|---|
| ELEC | Grid electricity, ISO New England | KWH | 0.0034 |   |   |   | 0.2451 | 0 | 2025A | eGRID2022 subregion NEWE, total output: 536.4 lb CO2, 0.063 lb CH4, 0.008 lb N2O per MWh |
| PV | On-site solar used on site | KWH | 0.0034 | 0 | 0 | 0 | 0 | 0 | 2025A | Zero at point of use |
| NG | Natural gas | THERM | 0.1 | 53.06 | 1 | 0.1 | 5.3114 | 0 | 2025A | 40 CFR 98 Tables C-1, C-2 |
| OIL2 | No. 2 heating oil | GAL | 0.138 | 73.96 | 3 | 0.6 | 10.24 | 0 | 2025A | 40 CFR 98 Tables C-1, C-2 |
| LPG | Propane | GAL | 0.091 | 62.87 | 3 | 0.6 | 5.7433 | 0 | 2025A | 40 CFR 98 Tables C-1, C-2 |
| DSL | Diesel, yard equipment | GAL | 0.138 | 73.96 | 3 | 0.6 | 10.24 | 0 | 2025A | As No. 2 oil; off-road CH4/N2O difference ignored |
| PEL | Wood pellets | TON | 17.48 | 93.8 | 7.2 | 3.6 | 20.1999 | 1639.62 | 2025A | 40 CFR 98 Tables C-1, C-2, wood and wood residuals |
| CORD | Cordwood | TON | 17.48 | 93.8 | 7.2 | 3.6 | 20.1999 | 1639.62 | 2025A | As above. No current users |

**Sheet: Waste\_Stream**

| WST\_ID | NAME | WASTE\_CODES | LB\_GAL | LB\_CY | USUAL\_DISPO |
|---|---|---|---|---|---|
| W01 | Spent acetone / resin solvent | F003, D001 | 7 |   | HAZ |
| W02 | FRP trim, offcuts and scrap | non-haz |   | 400 | LANDFILL |
| W03 | Shrink wrap (LDPE film) | non-haz |   | 60 | RECYCLE |
| W04 | Bottom-paint sanding dust and blast grit | test D008; normally non-haz special |   | 1900 | LANDFILL |
| W05 | Wash-pad solids and sludge | non-haz special | 9.2 |   | LANDFILL |
| W06 | Used oil | used oil | 7.3 |   | RECYCLE |
| W07 | Paint-related waste, liquid | D001, F005 | 8 |   | HAZ |
| W08 | Wood scrap, clean | non-haz |   | 300 | ENERGY |

**Sheet: Unit\_Conv**

| KEY | DOMAIN | UNIT | BASIS | FACTOR | TO |
|---|---|---|---|---|---|
| MAT\|LB | MAT | LB | MASS | 1 | lb |
| MAT\|KG | MAT | KG | MASS | 2.2046 | lb |
| MAT\|TON | MAT | TON | MASS | 2000 | lb; short ton |
| MAT\|GAL | MAT | GAL | VOL | 1 | gal |
| MAT\|QT | MAT | QT | VOL | 0.25 | gal |
| MAT\|PT | MAT | PT | VOL | 0.125 | gal |
| MAT\|L | MAT | L | VOL | 0.2642 | gal |
| MAT\|DRUM | MAT | DRUM | DRUM | 1 | x DRUM\_LB in Material |
| MAT\|PAIL | MAT | PAIL | PAIL | 1 | x PAIL\_LB in Material |
| EN\|KWH | EN | KWH |   | 1 | kWh |
| EN\|MWH | EN | MWH |   | 1000 | kWh |
| EN\|THERM | EN | THERM |   | 1 | therm |
| EN\|CCF | EN | CCF |   | 1.026 | therm; 1,026 Btu/scf |
| EN\|GAL | EN | GAL |   | 1 | gal |
| EN\|L | EN | L |   | 0.2642 | gal |
| EN\|TON | EN | TON |   | 1 | short ton |
| EN\|BAG40 | EN | BAG40 |   | 0.02 | short ton; 40 lb bag |
| WST\|LB | WST | LB | MASS | 1 | lb |
| WST\|TON | WST | TON | MASS | 2000 | lb; short ton |
| WST\|KG | WST | KG | MASS | 2.2046 | lb |
| WST\|GAL | WST | GAL | VOL | 1 | gal |
| WST\|DRUM | WST | DRUM | VOL | 55 | gal |
| WST\|CY | WST | CY | CY | 1 | x LB\_CY in Waste\_Stream |

**Sheet: Material\_Use**

| REC\_ID | QTR | FAC\_ID | MAT\_ID | METH\_ID | QTY\_REP | UNIT\_REP | QTY\_LB | QTY\_GAL | UEF\_LB\_TON | STYRENE\_LB | MMA\_LB | OTHER\_HAP\_LB | HAP\_LB | VOC\_LB | SOURCE\_REF |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| M0001 | 2025Q1 | F01 | RS-01 | FIT | 12130 | LB | 12130 | 1325.68 | 86.32 | 523.531 | 0 | 0 | 523.531 | 523.531 | RET-2025Q1-F01 |
| M0002 | 2025Q1 | F01 | RS-01 | HAND | 5050 | LB | 5050 | 551.913 | 111.56 | 281.689 | 0 | 0 | 281.689 | 281.689 | RET-2025Q1-F01 |
| M0003 | 2025Q1 | F01 | RS-04 | HAND | 4.5 | DRUM | 2025 | 231.429 | 151.6 | 153.495 | 0 | 0 | 153.495 | 153.495 | RET-2025Q1-F01 |
| M0004 | 2025Q1 | F01 | GC-01 | GCSPR | 1300 | LB | 1300 | 120.37 | 284.8 | 185.12 | 39 | 0 | 224.12 | 224.12 | RET-2025Q1-F01 |
| M0005 | 2025Q1 | F01 | PY-01 | HAND | 12 | PAIL | 576 | 60 | 45.36 | 13.0637 | 0 | 0 | 13.0637 | 13.0637 | RET-2025Q1-F01 |
| M0006 | 2025Q1 | F01 | CT-05 | COAT | 21 | GAL | 243.6 | 21 | 0 | 0 | 0 | 19.488 | 19.488 | 58.8 | RET-2025Q1-F01 |
| M0007 | 2025Q1 | F01 | CT-03 | COAT | 17 | GAL | 164.9 | 17 | 0 | 0 | 0 | 9.894 | 9.894 | 59.5 | RET-2025Q1-F01 |
| M0008 | 2025Q1 | F01 | SV-01 | COAT | 4.5 | DRUM | 1633.5 | 247.5 | 0 | 0 | 0 | 0 | 0 | 0 | RET-2025Q1-F01 |
| M0009 | 2025Q1 | F01 | CA-01 | COAT | 310 | LB | 310 | 33.6957 | 0 | 0 | 0 | 0 | 0 | 0 | RET-2025Q1-F01 |
| M0010 | 2025Q1 | F02 | CT-01 | COAT | 54 | GAL | 820.8 | 54 | 0 | 0 | 0 | 77.976 | 77.976 | 180.36 | RET-2025Q1-F02 |
| M0011 | 2025Q1 | F02 | CT-02 | COAT | 16 | GAL | 273.6 | 16 | 0 | 0 | 0 | 30.096 | 30.096 | 52.48 | RET-2025Q1-F02 |
| M0012 | 2025Q1 | F02 | CT-03 | COAT | 15 | GAL | 145.5 | 15 | 0 | 0 | 0 | 8.73 | 8.73 | 52.5 | RET-2025Q1-F02 |
| M0013 | 2025Q1 | F02 | CT-06 | COAT | 14 | GAL | 105 | 14 | 0 | 0 | 0 | 1.05 | 1.05 | 51.8 | RET-2025Q1-F02 |
| M0014 | 2025Q1 | F02 | CT-07 | COAT | 4 | GAL | 29.4 | 4 | 0 | 0 | 0 | 6.468 | 6.468 | 29.4 | RET-2025Q1-F02 |
| M0015 | 2025Q1 | F02 | EP-01 | COAT | 11 | GAL | 105.6 | 11 | 0 | 0 | 0 | 0 | 0 | 0.88 | RET-2025Q1-F02 |
| M0016 | 2025Q1 | F02 | EP-02 | COAT | 3 | GAL | 25.2 | 3 | 0 | 0 | 0 | 0 | 0 | 1.05 | RET-2025Q1-F02 |
| M0017 | 2025Q1 | F02 | SV-01 | COAT | 19 | GAL | 125.4 | 19 | 0 | 0 | 0 | 0 | 0 | 0 | RET-2025Q1-F02 |
| M0018 | 2025Q1 | F02 | SV-02 | COAT | 10 | GAL | 64 | 10 | 0 | 0 | 0 | 0 | 0 | 64 | RET-2025Q1-F02 |
| M0019 | 2025Q1 | F02 | CT-04 | COAT | 6 | GAL | 59.4 | 6 | 0 | 0 | 0 | 1.782 | 1.782 | 19.2 | RET-2025Q1-F02 |
| M0020 | 2025Q1 | F03 | RS-05 | INF | 3930 | KG | 8664.16 | 998.175 | 28.2 | 122.165 | 0 | 0 | 122.165 | 122.165 | RET-2025Q1-F03 |
| M0021 | 2025Q1 | F03 | RS-04 | VBAG | 4.5 | DRUM | 2025 | 231.429 | 121.28 | 122.796 | 0 | 0 | 122.796 | 122.796 | RET-2025Q1-F03 |
| M0022 | 2025Q1 | F03 | GC-02 | GCSPR | 840 | LB | 840 | 79.2453 | 314.793 | 132.213 | 31.5 | 0 | 163.713 | 163.713 | RET-2025Q1-F03 |
| M0023 | 2025Q1 | F03 | PY-01 | HAND | 5 | PAIL | 240 | 25 | 45.36 | 5.4432 | 0 | 0 | 5.4432 | 5.4432 | RET-2025Q1-F03 |
| M0024 | 2025Q1 | F03 | SV-01 | COAT | 56 | GAL | 369.6 | 56 | 0 | 0 | 0 | 0 | 0 | 0 | RET-2025Q1-F03 |
| M0025 | 2025Q1 | F03 | CT-05 | COAT | 11 | GAL | 127.6 | 11 | 0 | 0 | 0 | 10.208 | 10.208 | 30.8 | RET-2025Q1-F03 |
| M0026 | 2025Q1 | F03 | CA-01 | COAT | 60 | KG | 132.277 | 14.378 | 0 | 0 | 0 | 0 | 0 | 0 | RET-2025Q1-F03 |
| M0027 | 2025Q1 | F04 | CT-01 | COAT | 58 | GAL | 881.6 | 58 | 0 | 0 | 0 | 83.752 | 83.752 | 193.72 | RET-2025Q1-F04 |
| M0028 | 2025Q1 | F04 | CT-03 | COAT | 16 | GAL | 155.2 | 16 | 0 | 0 | 0 | 9.312 | 9.312 | 56 | RET-2025Q1-F04 |
| M0029 | 2025Q1 | F04 | CT-05 | COAT | 11 | GAL | 127.6 | 11 | 0 | 0 | 0 | 10.208 | 10.208 | 30.8 | RET-2025Q1-F04 |
| M0030 | 2025Q1 | F04 | CT-07 | COAT | 5 | GAL | 36.75 | 5 | 0 | 0 | 0 | 8.085 | 8.085 | 36.75 | RET-2025Q1-F04 |
| M0031 | 2025Q1 | F04 | RS-03 | HAND | 430 | LB | 430 | 47.5138 | 140.16 | 30.1344 | 0 | 0 | 30.1344 | 30.1344 | RET-2025Q1-F04 |
| M0032 | 2025Q1 | F04 | GC-04 | HAND | 2 | PAIL | 104 | 10 | 94.4 | 4.9088 | 2.34 | 0 | 7.2488 | 7.2488 | RET-2025Q1-F04 |
| M0033 | 2025Q1 | F04 | SV-01 | COAT | 39 | GAL | 257.4 | 39 | 0 | 0 | 0 | 0 | 0 | 0 | RET-2025Q1-F04 |
| M0034 | 2025Q1 | F04 | SV-03 | COAT | 10 | GAL | 66.5 | 10 | 0 | 0 | 0 | 2.66 | 2.66 | 66.5 | RET-2025Q1-F04 |
| M0035 | 2025Q1 | F05 | CT-01 | COAT | 30 | GAL | 456 | 30 | 0 | 0 | 0 | 43.32 | 43.32 | 100.2 | RET-2025Q1-F05 |
| M0036 | 2025Q1 | F05 | CT-09 | COAT | 6 | GAL | 80.4 | 6 | 0 | 0 | 0 | 0 | 0 | 6.9 | RET-2025Q1-F05 |
| M0037 | 2025Q1 | F05 | CT-06 | COAT | 34 | QT | 63.75 | 8.5 | 0 | 0 | 0 | 0.6375 | 0.6375 | 31.45 | RET-2025Q1-F05 |
| M0038 | 2025Q1 | F05 | CT-08 | COAT | 2 | GAL | 16.2 | 2 | 0 | 0 | 0 | 2.43 | 2.43 | 10.2 | RET-2025Q1-F05 |
| M0039 | 2025Q1 | F05 | RS-01 | HAND | 31 | GAL | 283.65 | 31 | 111.56 | 15.822 | 0 | 0 | 15.822 | 15.822 | RET-2025Q1-F05 |
| M0040 | 2025Q1 | F05 | SV-01 | COAT | 15 | GAL | 99 | 15 | 0 | 0 | 0 | 0 | 0 | 0 | RET-2025Q1-F05 |
| M0041 | 2025Q1 | F05 | SV-02 | COAT | 8 | GAL | 51.2 | 8 | 0 | 0 | 0 | 0 | 0 | 51.2 | RET-2025Q1-F05 |
| M0042 | 2025Q1 | F06 | RS-01 | HAND | 3990 | LB | 3990 | 436.066 | 111.56 | 222.562 | 0 | 0 | 222.562 | 222.562 | RET-2025Q1-F06 |
| M0043 | 2025Q1 | F06 | GC-01 | GCSPR | 440 | LB | 440 | 40.7407 | 284.8 | 62.656 | 13.2 | 0 | 75.856 | 75.856 | RET-2025Q1-F06 |
| M0044 | 2025Q1 | F06 | PY-01 | HAND | 4 | PAIL | 192 | 20 | 45.36 | 4.3546 | 0 | 0 | 4.3546 | 4.3546 | RET-2025Q1-F06 |
| M0045 | 2025Q1 | F06 | SV-01 | COAT | 42 | GAL | 277.2 | 42 | 0 | 0 | 0 | 0 | 0 | 0 | RET-2025Q1-F06 |
| M0046 | 2025Q1 | F06 | CT-04 | COAT | 9 | GAL | 89.1 | 9 | 0 | 0 | 0 | 2.673 | 2.673 | 28.8 | RET-2025Q1-F06 |
| M0047 | 2025Q1 | F06 | CA-01 | COAT | 60 | LB | 60 | 6.5217 | 0 | 0 | 0 | 0 | 0 | 0 | RET-2025Q1-F06 |
| M0048 | 2025Q1 | F07 | RS-02 | FIT | 20790 | LB | 20790 | 2279.61 | 70.62 | 734.095 | 0 | 0 | 734.095 | 734.095 | RET-2025Q1-F07 |
| M0049 | 2025Q1 | F07 | RS-03 | HAND | 24 | DRUM | 12000 | 1325.97 | 140.16 | 840.96 | 0 | 0 | 840.96 | 840.96 | RET-2025Q1-F07 |
| M0050 | 2025Q1 | F07 | RS-04 | HAND | 10 | DRUM | 4500 | 514.286 | 151.6 | 341.1 | 0 | 0 | 341.1 | 341.1 | RET-2025Q1-F07 |
| M0051 | 2025Q1 | F07 | GC-01 | GCSPR | 3120 | LB | 3120 | 288.889 | 284.8 | 444.288 | 93.6 | 0 | 537.888 | 537.888 | RET-2025Q1-F07 |
| M0052 | 2025Q1 | F07 | GC-02 | GCSPR | 1030 | LB | 1030 | 97.1698 | 314.793 | 162.118 | 38.625 | 0 | 200.743 | 200.743 | RET-2025Q1-F07 |
| M0053 | 2025Q1 | F07 | PY-01 | HAND | 31 | PAIL | 1488 | 155 | 45.36 | 33.7478 | 0 | 0 | 33.7478 | 33.7478 | RET-2025Q1-F07 |
| M0054 | 2025Q1 | F07 | SV-01 | COAT | 6.5 | DRUM | 2359.5 | 357.5 | 0 | 0 | 0 | 0 | 0 | 0 | RET-2025Q1-F07 |
| M0055 | 2025Q1 | F07 | SV-04 | COAT | 9 | GAL | 60.3 | 9 | 0 | 0 | 0 | 10.854 | 10.854 | 60.3 | RET-2025Q1-F07 |
| M0056 | 2025Q1 | F07 | CT-05 | COAT | 34 | GAL | 394.4 | 34 | 0 | 0 | 0 | 31.552 | 31.552 | 95.2 | RET-2025Q1-F07 |
| M0057 | 2025Q1 | F07 | CA-01 | COAT | 680 | LB | 680 | 73.913 | 0 | 0 | 0 | 0 | 0 | 0 | RET-2025Q1-F07 |
| M0058 | 2025Q1 | F07 | GC-03 | GCSPR | 2 | PAIL | 100 | 10.101 | 480.626 | 24.0313 | 0 | 0 | 24.0313 | 24.0313 | RET-2025Q1-F07 |
| M0059 | 2025Q1 | F07 | RS-06 | HAND | 3 | DRUM | 1650 | 163.366 | 75.6 | 62.37 | 0 | 0 | 62.37 | 62.37 | RET-2025Q1-F07 |

… (269 more rows and more columns in the original file)

**Sheet: Energy\_Use**

| REC\_ID | QTR | FAC\_ID | EN\_ID | QTY\_REP | UNIT\_REP | QTY\_STD | MMBTU | CO2E\_T | CO2BIO\_T | SOURCE\_REF | QA\_FLAG | STATUS | LOAD\_DATE | NOTE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E0001 | 2025Q1 | F01 | ELEC | 70380 | KWH | 70380 | 240.137 | 17.248 | 0 | RET-2025Q1-F01 | BASE | ACTIVE | 2025-05-12 |   |
| E0002 | 2025Q1 | F01 | NG | 3075 | CCF | 3154.95 | 315.495 | 16.7574 | 0 | RET-2025Q1-F01 | BASE | ACTIVE | 2025-05-12 |   |
| E0003 | 2025Q1 | F01 | DSL | 122 | GAL | 122 | 16.836 | 1.2493 | 0 | RET-2025Q1-F01 | BASE;EST | ACTIVE | 2025-05-12 |   |
| E0004 | 2025Q1 | F02 | ELEC | 22420 | KWH | 22420 | 76.497 | 5.4944 | 0 | RET-2025Q1-F02 | BASE | ACTIVE | 2025-05-12 |   |
| E0005 | 2025Q1 | F02 | OIL2 | 1443 | GAL | 1443 | 199.134 | 14.7763 | 0 | RET-2025Q1-F02 | BASE | ACTIVE | 2025-05-12 |   |
| E0006 | 2025Q1 | F02 | LPG | 87 | GAL | 87 | 7.917 | 0.4997 | 0 | RET-2025Q1-F02 | BASE | ACTIVE | 2025-05-12 |   |
| E0007 | 2025Q1 | F02 | DSL | 105 | GAL | 105 | 14.49 | 1.0752 | 0 | RET-2025Q1-F02 | BASE;EST | ACTIVE | 2025-05-12 |   |
| E0008 | 2025Q1 | F03 | ELEC | 44420 | KWH | 44420 | 151.561 | 10.886 | 0 | RET-2025Q1-F03 | BASE | ACTIVE | 2025-05-12 |   |
| E0009 | 2025Q1 | F03 | PV | 15200 | KWH | 15200 | 51.8624 | 0 | 0 | RET-2025Q1-F03 | BASE | ACTIVE | 2025-05-12 |   |
| E0010 | 2025Q1 | F03 | LPG | 2726 | GAL | 2726 | 248.066 | 15.6562 | 0 | RET-2025Q1-F03 | BASE | ACTIVE | 2025-05-12 |   |
| E0011 | 2025Q1 | F04 | ELEC | 26550 | KWH | 26550 | 90.5886 | 6.5066 | 0 | RET-2025Q1-F04 | BASE | ACTIVE | 2025-05-12 |   |
| E0012 | 2025Q1 | F04 | OIL2 | 2037 | GAL | 2037 | 281.106 | 20.8589 | 0 | RET-2025Q1-F04 | BASE | ACTIVE | 2025-05-12 |   |
| E0013 | 2025Q1 | F04 | DSL | 128 | GAL | 128 | 17.664 | 1.3107 | 0 | RET-2025Q1-F04 | BASE | ACTIVE | 2025-05-12 |   |
| E0014 | 2025Q1 | F05 | ELEC | 13280 | KWH | 13280 | 45.3114 | 3.2545 | 0 | RET-2025Q1-F05 | BASE | ACTIVE | 2025-05-12 |   |
| E0015 | 2025Q1 | F05 | LPG | 1430 | GAL | 1430 | 130.13 | 8.2129 | 0 | RET-2025Q1-F05 | BASE | ACTIVE | 2025-05-12 |   |
| E0016 | 2025Q1 | F05 | DSL | 46 | GAL | 46 | 6.348 | 0.471 | 0 | RET-2025Q1-F05 | BASE | ACTIVE | 2025-05-12 |   |
| E0017 | 2025Q1 | F06 | ELEC | 10210 | KWH | 10210 | 34.8365 | 2.5022 | 0 | RET-2025Q1-F06 | BASE | ACTIVE | 2025-05-12 |   |
| E0018 | 2025Q1 | F06 | OIL2 | 1107 | GAL | 1107 | 152.766 | 11.3357 | 0 | RET-2025Q1-F06 | BASE | ACTIVE | 2025-05-12 |   |
| E0019 | 2025Q1 | F07 | ELEC | 107020 | KWH | 107020 | 365.152 | 26.2273 | 0 | RET-2025Q1-F07 | BASE | ACTIVE | 2025-05-12 |   |
| E0020 | 2025Q1 | F07 | OIL2 | 6561 | GAL | 6561 | 905.418 | 67.1847 | 0 | RET-2025Q1-F07 | BASE | ACTIVE | 2025-05-12 |   |
| E0021 | 2025Q1 | F07 | LPG | 412 | GAL | 412 | 37.492 | 2.3662 | 0 | RET-2025Q1-F07 | BASE | ACTIVE | 2025-05-12 |   |
| E0022 | 2025Q1 | F08 | ELEC | 22540 | KWH | 22540 | 76.9065 | 5.5239 | 0 | RET-2025Q1-F08 | BASE | ACTIVE | 2025-05-12 |   |
| E0023 | 2025Q1 | F08 | PEL | 281 | BAG40 | 5.62 | 98.2376 | 0.1135 | 9.2147 | RET-2025Q1-F08 | BASE | ACTIVE | 2025-05-12 |   |
| E0024 | 2025Q1 | F08 | LPG | 214 | GAL | 214 | 19.474 | 1.2291 | 0 | RET-2025Q1-F08 | BASE | ACTIVE | 2025-05-12 |   |
| E0025 | 2025Q1 | F08 | DSL | 35 | GAL | 35 | 4.83 | 0.3584 | 0 | RET-2025Q1-F08 | BASE;EST | ACTIVE | 2025-05-12 |   |
| E0026 | 2025Q2 | F01 | ELEC | 59040 | KWH | 59040 | 201.445 | 14.4689 | 0 | RET-2025Q2-F01 | BASE | ACTIVE | 2025-08-11 |   |
| E0027 | 2025Q2 | F01 | NG | 1170 | CCF | 1200.42 | 120.042 | 6.376 | 0 | RET-2025Q2-F01 | BASE | ACTIVE | 2025-08-11 |   |
| E0028 | 2025Q2 | F01 | DSL | 130 | GAL | 130 | 17.94 | 1.3312 | 0 | RET-2025Q2-F01 | BASE;EST | ACTIVE | 2025-08-11 |   |
| E0029 | 2025Q2 | F02 | ELEC | 19290 | KWH | 19290 | 65.8175 | 4.7274 | 0 | RET-2025Q2-F02 | BASE | ACTIVE | 2025-08-11 |   |
| E0030 | 2025Q2 | F02 | OIL2 | 456 | GAL | 456 | 62.928 | 4.6694 | 0 | RET-2025Q2-F02 | BASE | ACTIVE | 2025-08-11 |   |
| E0031 | 2025Q2 | F02 | LPG | 90 | GAL | 90 | 8.19 | 0.5169 | 0 | RET-2025Q2-F02 | BASE | ACTIVE | 2025-08-11 |   |
| E0032 | 2025Q2 | F02 | DSL | 230 | GAL | 230 | 31.74 | 2.3552 | 0 | RET-2025Q2-F02 | BASE;EST | ACTIVE | 2025-08-11 |   |
| E0033 | 2025Q2 | F03 | ELEC | 39380 | KWH | 39380 | 134.365 | 9.6508 | 0 | RET-2025Q2-F03 | BASE | ACTIVE | 2025-08-11 |   |
| E0034 | 2025Q2 | F03 | PV | 20430 | KWH | 20430 | 69.7072 | 0 | 0 | RET-2025Q2-F03 | BASE | ACTIVE | 2025-08-11 |   |
| E0035 | 2025Q2 | F03 | LPG | 1065 | GAL | 1065 | 96.915 | 6.1166 | 0 | RET-2025Q2-F03 | BASE | ACTIVE | 2025-08-11 |   |
| E0036 | 2025Q2 | F04 | ELEC | 22330 | KWH | 22330 | 76.19 | 5.4724 | 0 | RET-2025Q2-F04 | BASE | ACTIVE | 2025-08-11 |   |
| E0037 | 2025Q2 | F04 | OIL2 | 601 | GAL | 601 | 82.938 | 6.1542 | 0 | RET-2025Q2-F04 | BASE | ACTIVE | 2025-08-11 |   |
| E0038 | 2025Q2 | F04 | DSL | 290 | GAL | 290 | 40.02 | 2.9696 | 0 | RET-2025Q2-F04 | BASE | ACTIVE | 2025-08-11 |   |
| E0039 | 2025Q2 | F05 | ELEC | 11250 | KWH | 11250 | 38.385 | 2.757 | 0 | RET-2025Q2-F05 | BASE | ACTIVE | 2025-08-11 |   |
| E0040 | 2025Q2 | F05 | LPG | 570 | GAL | 570 | 51.87 | 3.2737 | 0 | RET-2025Q2-F05 | BASE | ACTIVE | 2025-08-11 |   |
| E0041 | 2025Q2 | F05 | DSL | 110 | GAL | 110 | 15.18 | 1.1264 | 0 | RET-2025Q2-F05 | BASE | ACTIVE | 2025-08-11 |   |
| E0042 | 2025Q2 | F06 | ELEC | 8600 | KWH | 8600 | 29.3432 | 2.1076 | 0 | RET-2025Q2-F06 | BASE | ACTIVE | 2025-08-11 |   |
| E0043 | 2025Q2 | F06 | OIL2 | 330 | GAL | 330 | 45.54 | 3.3792 | 0 | RET-2025Q2-F06 | BASE | ACTIVE | 2025-08-11 |   |
| E0044 | 2025Q2 | F07 | ELEC | 97940 | KWH | 97940 | 334.171 | 24.0021 | 0 | RET-2025Q2-F07 | BASE | ACTIVE | 2025-08-11 |   |
| E0045 | 2025Q2 | F07 | OIL2 | 2055 | GAL | 2055 | 283.59 | 21.0432 | 0 | RET-2025Q2-F07 | BASE | ACTIVE | 2025-08-11 |   |
| E0046 | 2025Q2 | F07 | LPG | 440 | GAL | 440 | 40.04 | 2.527 | 0 | RET-2025Q2-F07 | BASE | ACTIVE | 2025-08-11 |   |
| E0047 | 2025Q2 | F08 | ELEC | 20830 | KWH | 20830 | 71.072 | 5.1048 | 0 | RET-2025Q2-F08 | BASE | ACTIVE | 2025-08-11 |   |
| E0048 | 2025Q2 | F08 | PEL | 84 | BAG40 | 1.68 | 29.3664 | 0.0339 | 2.7546 | RET-2025Q2-F08 | BASE | ACTIVE | 2025-08-11 |   |
| E0049 | 2025Q2 | F08 | LPG | 200 | GAL | 200 | 18.2 | 1.1487 | 0 | RET-2025Q2-F08 | BASE | ACTIVE | 2025-08-11 |   |
| E0050 | 2025Q2 | F08 | DSL | 80 | GAL | 80 | 11.04 | 0.8192 | 0 | RET-2025Q2-F08 | BASE;EST | ACTIVE | 2025-08-11 |   |
| E0051 | 2025Q3 | F01 | ELEC | 57610 | KWH | 57610 | 196.565 | 14.1184 | 0 | RET-2025Q3-F01 | BASE | ACTIVE | 2025-11-10 |   |
| E0052 | 2025Q3 | F01 | NG | 605 | CCF | 620.73 | 62.073 | 3.297 | 0 | RET-2025Q3-F01 | BASE | ACTIVE | 2025-11-10 |   |
| E0053 | 2025Q3 | F01 | DSL | 131 | GAL | 131 | 18.078 | 1.3414 | 0 | RET-2025Q3-F01 | BASE;EST | ACTIVE | 2025-11-10 |   |
| E0054 | 2025Q3 | F02 | ELEC | 19270 | KWH | 19270 | 65.7492 | 4.7225 | 0 | RET-2025Q3-F02 | BASE | ACTIVE | 2025-11-10 |   |
| E0055 | 2025Q3 | F02 | OIL2 | 66 | GAL | 66 | 9.108 | 0.6758 | 0 | RET-2025Q3-F02 | BASE | ACTIVE | 2025-11-10 |   |
| E0056 | 2025Q3 | F02 | LPG | 83 | GAL | 83 | 7.553 | 0.4767 | 0 | RET-2025Q3-F02 | BASE | ACTIVE | 2025-11-10 |   |
| E0057 | 2025Q3 | F02 | DSL | 54 | GAL | 54 | 7.452 | 0.553 | 0 | RET-2025Q3-F02 | BASE;EST | ACTIVE | 2025-11-10 |   |
| E0058 | 2025Q3 | F03 | ELEC | 39830 | KWH | 39830 | 135.9 | 9.7611 | 0 | RET-2025Q3-F03 | BASE | ACTIVE | 2025-11-10 |   |
| E0059 | 2025Q3 | F03 | PV | 20540 | KWH | 20540 | 70.0825 | 0 | 0 | RET-2025Q3-F03 | BASE | ACTIVE | 2025-11-10 |   |

… (66 more rows in the original file)

**Sheet: Waste\_Out**

| REC\_ID | QTR | FAC\_ID | WST\_ID | QTY\_REP | UNIT\_REP | QTY\_LB | DISPO | SOURCE\_REF | QA\_FLAG | STATUS | LOAD\_DATE | NOTE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| W0001 | 2025Q1 | F01 | W01 | 2 | DRUM | 770 | HAZ | RET-2025Q1-F01 | BASE | ACTIVE | 2025-05-12 |   |
| W0002 | 2025Q1 | F01 | W02 | 2.2 | TON | 4400 | LANDFILL | RET-2025Q1-F01 | BASE | ACTIVE | 2025-05-12 |   |
| W0003 | 2025Q1 | F02 | W03 | 2200 | LB | 2200 | RECYCLE | RET-2025Q1-F02 | BASE | ACTIVE | 2025-05-12 |   |
| W0004 | 2025Q1 | F02 | W04 | 0.5 | CY | 950 | LANDFILL | RET-2025Q1-F02 | BASE;EST | ACTIVE | 2025-05-12 |   |
| W0005 | 2025Q1 | F02 | W05 | 1.5 | DRUM | 759 | LANDFILL | RET-2025Q1-F02 | BASE | ACTIVE | 2025-05-12 |   |
| W0006 | 2025Q1 | F02 | W06 | 44 | GAL | 321.2 | RECYCLE | RET-2025Q1-F02 | BASE | ACTIVE | 2025-05-12 |   |
| W0007 | 2025Q1 | F03 | W01 | 1.5 | DRUM | 577.5 | HAZ | RET-2025Q1-F03 | BASE | ACTIVE | 2025-05-12 |   |
| W0008 | 2025Q1 | F03 | W02 | 4 | CY | 1600 | LANDFILL | RET-2025Q1-F03 | BASE;EST | ACTIVE | 2025-05-12 |   |
| W0009 | 2025Q1 | F04 | W03 | 2980 | LB | 2980 | RECYCLE | RET-2025Q1-F04 | BASE | ACTIVE | 2025-05-12 |   |
| W0010 | 2025Q1 | F04 | W04 | 0.5 | CY | 950 | LANDFILL | RET-2025Q1-F04 | BASE | ACTIVE | 2025-05-12 |   |
| W0011 | 2025Q1 | F04 | W06 | 51 | GAL | 372.3 | RECYCLE | RET-2025Q1-F04 | BASE | ACTIVE | 2025-05-12 |   |
| W0012 | 2025Q1 | F04 | W07 | 1 | DRUM | 440 | HAZ | RET-2025Q1-F04 | BASE | ACTIVE | 2025-05-12 |   |
| W0013 | 2025Q1 | F05 | W03 | 1300 | LB | 1300 | RECYCLE | RET-2025Q1-F05 | BASE | ACTIVE | 2025-05-12 |   |
| W0014 | 2025Q1 | F05 | W06 | 24 | GAL | 175.2 | RECYCLE | RET-2025Q1-F05 | BASE | ACTIVE | 2025-05-12 |   |
| W0015 | 2025Q1 | F06 | W02 | 3 | CY | 1200 | LANDFILL | RET-2025Q1-F06 | BASE | ACTIVE | 2025-05-12 |   |
| W0016 | 2025Q1 | F07 | W01 | 4 | DRUM | 1540 | HAZ | RET-2025Q1-F07 | BASE | ACTIVE | 2025-05-12 |   |
| W0017 | 2025Q1 | F07 | W02 | 7.4 | TON | 14800 | LANDFILL | RET-2025Q1-F07 | BASE | ACTIVE | 2025-05-12 |   |
| W0018 | 2025Q1 | F08 | W08 | 5 | CY | 1500 | ENERGY | RET-2025Q1-F08 | BASE;EST | ACTIVE | 2025-05-12 |   |
| W0019 | 2025Q1 | F08 | W03 | 570 | LB | 570 | RECYCLE | RET-2025Q1-F08 | BASE | ACTIVE | 2025-05-12 |   |
| W0020 | 2025Q1 | F08 | W07 | 0.5 | DRUM | 220 | HAZ | RET-2025Q1-F08 | BASE | ACTIVE | 2025-05-12 |   |
| W0021 | 2025Q2 | F01 | W01 | 2 | DRUM | 770 | HAZ | RET-2025Q2-F01 | BASE | ACTIVE | 2025-08-11 |   |
| W0022 | 2025Q2 | F01 | W02 | 2.3 | TON | 4600 | LANDFILL | RET-2025Q2-F01 | BASE | ACTIVE | 2025-08-11 |   |
| W0023 | 2025Q2 | F02 | W03 | 5180 | LB | 5180 | RECYCLE | RET-2025Q2-F02 | BASE | ACTIVE | 2025-08-11 |   |
| W0024 | 2025Q2 | F02 | W04 | 0.5 | CY | 950 | LANDFILL | RET-2025Q2-F02 | BASE;EST | ACTIVE | 2025-08-11 |   |
| W0025 | 2025Q2 | F02 | W05 | 3 | DRUM | 1518 | LANDFILL | RET-2025Q2-F02 | BASE | ACTIVE | 2025-08-11 |   |
| W0026 | 2025Q2 | F02 | W06 | 279 | GAL | 2036.7 | RECYCLE | RET-2025Q2-F02 | BASE | ACTIVE | 2025-08-11 |   |
| W0027 | 2025Q2 | F03 | W01 | 1.5 | DRUM | 577.5 | HAZ | RET-2025Q2-F03 | BASE | ACTIVE | 2025-08-11 |   |
| W0028 | 2025Q2 | F03 | W02 | 4 | CY | 1600 | LANDFILL | RET-2025Q2-F03 | BASE;EST | ACTIVE | 2025-08-11 |   |
| W0029 | 2025Q2 | F04 | W03 | 6500 | LB | 6500 | RECYCLE | RET-2025Q2-F04 | BASE | ACTIVE | 2025-08-11 |   |
| W0030 | 2025Q2 | F04 | W04 | 1.5 | CY | 2850 | LANDFILL | RET-2025Q2-F04 | BASE | ACTIVE | 2025-08-11 |   |
| W0031 | 2025Q2 | F04 | W06 | 360 | GAL | 2628 | RECYCLE | RET-2025Q2-F04 | BASE | ACTIVE | 2025-08-11 |   |
| W0032 | 2025Q2 | F04 | W07 | 1 | DRUM | 440 | HAZ | RET-2025Q2-F04 | BASE | ACTIVE | 2025-08-11 |   |
| W0033 | 2025Q2 | F05 | W03 | 2890 | LB | 2890 | RECYCLE | RET-2025Q2-F05 | BASE | ACTIVE | 2025-08-11 |   |
| W0034 | 2025Q2 | F05 | W06 | 150 | GAL | 1095 | RECYCLE | RET-2025Q2-F05 | BASE | ACTIVE | 2025-08-11 |   |
| W0035 | 2025Q2 | F06 | W02 | 3 | CY | 1200 | LANDFILL | RET-2025Q2-F06 | BASE | ACTIVE | 2025-08-11 |   |
| W0036 | 2025Q2 | F07 | W01 | 4.5 | DRUM | 1732.5 | HAZ | RET-2025Q2-F07 | BASE | ACTIVE | 2025-08-11 |   |
| W0037 | 2025Q2 | F07 | W02 | 7 | TON | 14000 | LANDFILL | RET-2025Q2-F07 | BASE | ACTIVE | 2025-08-11 |   |
| W0038 | 2025Q2 | F08 | W08 | 5 | CY | 1500 | ENERGY | RET-2025Q2-F08 | BASE;EST | ACTIVE | 2025-08-11 |   |
| W0039 | 2025Q2 | F08 | W03 | 1320 | LB | 1320 | RECYCLE | RET-2025Q2-F08 | BASE | ACTIVE | 2025-08-11 |   |
| W0040 | 2025Q2 | F08 | W07 | 0.5 | DRUM | 220 | HAZ | RET-2025Q2-F08 | BASE | ACTIVE | 2025-08-11 |   |
| W0041 | 2025Q3 | F01 | W01 | 2 | DRUM | 770 | HAZ | RET-2025Q3-F01 | BASE | ACTIVE | 2025-11-10 |   |
| W0042 | 2025Q3 | F01 | W02 | 2.1 | TON | 4200 | LANDFILL | RET-2025Q3-F01 | BASE | ACTIVE | 2025-11-10 |   |
| W0043 | 2025Q3 | F02 | W03 | 1220 | LB | 1220 | RECYCLE | RET-2025Q3-F02 | BASE | ACTIVE | 2025-11-10 |   |
| W0044 | 2025Q3 | F02 | W04 | 0.5 | CY | 950 | LANDFILL | RET-2025Q3-F02 | BASE;EST | ACTIVE | 2025-11-10 |   |
| W0045 | 2025Q3 | F02 | W05 | 0.5 | DRUM | 253 | LANDFILL | RET-2025Q3-F02 | BASE | ACTIVE | 2025-11-10 |   |
| W0046 | 2025Q3 | F02 | W06 | 159 | GAL | 1160.7 | RECYCLE | RET-2025Q3-F02 | BASE | ACTIVE | 2025-11-10 |   |
| W0047 | 2025Q3 | F03 | W01 | 1.5 | DRUM | 577.5 | HAZ | RET-2025Q3-F03 | BASE | ACTIVE | 2025-11-10 |   |
| W0048 | 2025Q3 | F03 | W02 | 3.5 | CY | 1400 | LANDFILL | RET-2025Q3-F03 | BASE;EST | ACTIVE | 2025-11-10 |   |
| W0049 | 2025Q3 | F04 | W03 | 1650 | LB | 1650 | RECYCLE | RET-2025Q3-F04 | BASE | ACTIVE | 2025-11-10 |   |
| W0050 | 2025Q3 | F04 | W04 | 0.5 | CY | 950 | LANDFILL | RET-2025Q3-F04 | BASE | ACTIVE | 2025-11-10 |   |
| W0051 | 2025Q3 | F04 | W06 | 216 | GAL | 1576.8 | RECYCLE | RET-2025Q3-F04 | BASE | ACTIVE | 2025-11-10 |   |
| W0052 | 2025Q3 | F04 | W07 | 1 | DRUM | 440 | HAZ | RET-2025Q3-F04 | BASE | ACTIVE | 2025-11-10 |   |
| W0053 | 2025Q3 | F05 | W03 | 750 | LB | 750 | RECYCLE | RET-2025Q3-F05 | BASE | ACTIVE | 2025-11-10 |   |
| W0054 | 2025Q3 | F05 | W06 | 94 | GAL | 686.2 | RECYCLE | RET-2025Q3-F05 | BASE | ACTIVE | 2025-11-10 |   |
| W0055 | 2025Q3 | F06 | W02 | 2.5 | CY | 1000 | LANDFILL | RET-2025Q3-F06 | BASE | ACTIVE | 2025-11-10 |   |
| W0056 | 2025Q3 | F07 | W01 | 4 | DRUM | 1540 | HAZ | RET-2025Q3-F07 | BASE | ACTIVE | 2025-11-10 |   |
| W0057 | 2025Q3 | F07 | W02 | 6.4 | TON | 12800 | LANDFILL | RET-2025Q3-F07 | BASE | ACTIVE | 2025-11-10 |   |
| W0058 | 2025Q3 | F08 | W08 | 5 | CY | 1500 | ENERGY | RET-2025Q3-F08 | BASE;EST | ACTIVE | 2025-11-10 |   |
| W0059 | 2025Q3 | F08 | W03 | 340 | LB | 340 | RECYCLE | RET-2025Q3-F08 | BASE | ACTIVE | 2025-11-10 |   |

… (41 more rows in the original file)

**Sheet: Rolling\_12**

| 12-month rolling totals |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Window | 2025Q2 | 2025Q3 | 2025Q4 | 2026Q1 |   | Change B2:E2 to move the window. Short tons, except energy (MMBtu) and CO2e (metric tons, fossil and grid only). |   |   |   |   |   |   |   |
| FAC\_ID | FAC\_NAME | STYRENE\_T | HAP\_T | VOC\_T | LIM\_STYRENE | LIM\_HAP | LIM\_VOC | PCT\_STYRENE | PCT\_HAP | PCT\_VOC | STATUS | MMBTU | CO2E\_T |
| F01 | Fore River Boat Works | 2.4081 | 2.5506 | 2.7339 | 3.6 | 4.5 | 5 | 0.6689 | 0.5668 | 0.5468 | OK | 1726.26 | 109.074 |
| F02 | Cousins Narrows Yacht Yard | 0 | 0.2512 | 0.8581 |   |   |   |   |   |   | NO LIMIT | 803.963 | 58.6069 |
| F03 | Quahog Bay Composites | 0.7733 | 0.8572 | 0.9003 | 1.5 | 2 | 3 | 0.5155 | 0.4286 | 0.3001 | OK | 1419.4 | 80.0626 |
| F04 | Sheepscot Marine - Wiscasset | 0.075 | 0.3215 | 0.8763 |   | 1 | 3 |   | 0.3215 | 0.2921 | OK | 1042.71 | 76.5887 |
| F05 | Sheepscot Marine - Boothbay | 0.0309 | 0.1242 | 0.4183 |   |   |   |   |   |   | NO LIMIT | 580.103 | 38.4128 |
| F06 | Medomak Boat Company | 0.5568 | 0.5884 | 0.6421 | 1.5 | 2 | 3 | 0.3712 | 0.2942 | 0.214 | OK | 462.469 | 34.036 |
| F07 | Owls Head Lamination | 4.9143 | 5.2569 | 5.4784 | 6 | 7.5 | 8 | 0.819 | 0.7009 | 0.6848 | WATCH | 3601.92 | 262.149 |
| F08 | Eggemoggin Yacht Services | 0 | 0.1379 | 0.7541 |   |   |   |   |   |   | NO LIMIT | 625.85 | 29.477 |

**Sheet: Load\_Log**

| LOAD\_ID | LOAD\_DATE | QTR | FAC\_ID | SOURCE\_REF | N\_MAT | N\_EN | N\_WST | N\_VAR | N\_NEW | N\_EST | LOADED\_BY | COMMENT |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| L-2025Q1-F01 | 2025-05-12 | 2025Q1 | F01 | RET-2025Q1-F01 | 9 | 3 | 2 | 0 | 0 | 1 | SM | First load. No prior year, so no VAR or NEW tests in 2025. |
| L-2025Q1-F02 | 2025-05-12 | 2025Q1 | F02 | RET-2025Q1-F02 | 10 | 4 | 4 | 0 | 0 | 3 | SM |   |
| L-2025Q1-F03 | 2025-05-12 | 2025Q1 | F03 | RET-2025Q1-F03 | 7 | 3 | 2 | 0 | 0 | 1 | SM |   |
| L-2025Q1-F04 | 2025-05-12 | 2025Q1 | F04 | RET-2025Q1-F04 | 8 | 3 | 4 | 0 | 0 | 0 | SM |   |
| L-2025Q1-F05 | 2025-05-12 | 2025Q1 | F05 | RET-2025Q1-F05 | 7 | 3 | 2 | 0 | 0 | 0 | SM |   |
| L-2025Q1-F06 | 2025-05-12 | 2025Q1 | F06 | RET-2025Q1-F06 | 6 | 2 | 1 | 0 | 0 | 0 | SM |   |
| L-2025Q1-F07 | 2025-05-12 | 2025Q1 | F07 | RET-2025Q1-F07 | 12 | 3 | 2 | 0 | 0 | 0 | SM |   |
| L-2025Q1-F08 | 2025-05-12 | 2025Q1 | F08 | RET-2025Q1-F08 | 8 | 4 | 3 | 0 | 0 | 2 | SM |   |
| L-2025Q2-F01 | 2025-08-11 | 2025Q2 | F01 | RET-2025Q2-F01 | 9 | 3 | 2 | 0 | 0 | 1 | SM |   |
| L-2025Q2-F02 | 2025-08-11 | 2025Q2 | F02 | RET-2025Q2-F02 | 9 | 4 | 4 | 0 | 0 | 3 | SM |   |
| L-2025Q2-F03 | 2025-08-11 | 2025Q2 | F03 | RET-2025Q2-F03 | 7 | 3 | 2 | 0 | 0 | 1 | SM |   |
| L-2025Q2-F04 | 2025-08-11 | 2025Q2 | F04 | RET-2025Q2-F04 | 8 | 3 | 4 | 0 | 0 | 0 | SM |   |
| L-2025Q2-F05 | 2025-08-11 | 2025Q2 | F05 | RET-2025Q2-F05 | 7 | 3 | 2 | 0 | 0 | 0 | SM |   |
| L-2025Q2-F06 | 2025-08-11 | 2025Q2 | F06 | RET-2025Q2-F06 | 6 | 2 | 1 | 0 | 0 | 0 | SM |   |
| L-2025Q2-F07 | 2025-08-11 | 2025Q2 | F07 | RET-2025Q2-F07 | 10 | 3 | 2 | 0 | 0 | 0 | SM |   |
| L-2025Q2-F08 | 2025-08-11 | 2025Q2 | F08 | RET-2025Q2-F08 | 8 | 4 | 3 | 0 | 0 | 2 | SM |   |
| L-2025Q3-F01 | 2025-11-10 | 2025Q3 | F01 | RET-2025Q3-F01 | 9 | 3 | 2 | 0 | 0 | 1 | SM |   |
| L-2025Q3-F02 | 2025-11-10 | 2025Q3 | F02 | RET-2025Q3-F02 | 9 | 4 | 4 | 0 | 0 | 3 | SM |   |
| L-2025Q3-F03 | 2025-11-10 | 2025Q3 | F03 | RET-2025Q3-F03 | 7 | 3 | 2 | 0 | 0 | 1 | SM | QUERY: infusion resin high for hulls reported. Asked Julie Jenkins 2025-11-12. Closed 2026-01-22, see R-001. |
| L-2025Q3-F04 | 2025-11-10 | 2025Q3 | F04 | RET-2025Q3-F04 | 8 | 3 | 4 | 0 | 0 | 0 | SM |   |
| L-2025Q3-F05 | 2025-11-10 | 2025Q3 | F05 | RET-2025Q3-F05 | 7 | 3 | 2 | 0 | 0 | 0 | SM |   |
| L-2025Q3-F06 | 2025-11-10 | 2025Q3 | F06 | RET-2025Q3-F06 | 6 | 2 | 1 | 0 | 0 | 0 | SM |   |
| L-2025Q3-F07 | 2025-11-10 | 2025Q3 | F07 | RET-2025Q3-F07 | 12 | 3 | 2 | 0 | 0 | 0 | SM |   |
| L-2025Q3-F08 | 2025-11-10 | 2025Q3 | F08 | RET-2025Q3-F08 | 8 | 4 | 3 | 0 | 0 | 2 | SM |   |
| L-2025Q4-F01 | 2026-02-09 | 2025Q4 | F01 | RET-2025Q4-F01 | 9 | 3 | 2 | 0 | 0 | 1 | SM |   |
| L-2025Q4-F02 | 2026-02-09 | 2025Q4 | F02 | RET-2025Q4-F02 | 10 | 4 | 4 | 0 | 0 | 3 | SM |   |
| L-2025Q4-F03 | 2026-02-09 | 2025Q4 | F03 | RET-2025Q4-F03 | 7 | 3 | 2 | 0 | 0 | 1 | SM |   |
| L-2025Q4-F04 | 2026-02-09 | 2025Q4 | F04 | RET-2025Q4-F04 | 8 | 3 | 4 | 0 | 0 | 0 | SM |   |
| L-2025Q4-F05 | 2026-02-09 | 2025Q4 | F05 | RET-2025Q4-F05 | 7 | 3 | 2 | 0 | 0 | 0 | SM |   |
| L-2025Q4-F06 | 2026-02-09 | 2025Q4 | F06 | RET-2025Q4-F06 | 6 | 2 | 1 | 0 | 0 | 0 | SM |   |
| L-2025Q4-F07 | 2026-02-09 | 2025Q4 | F07 | RET-2025Q4-F07 | 10 | 3 | 2 | 0 | 0 | 0 | SM | Return arrived 2026-02-03, two weeks late. |
| L-2025Q4-F08 | 2026-02-09 | 2025Q4 | F08 | RET-2025Q4-F08 | 8 | 4 | 3 | 0 | 0 | 2 | SM |   |
| L-2026Q1-F01 | 2026-05-11 | 2026Q1 | F01 | RET-2026Q1-F01 | 9 | 3 | 2 | 0 | 0 | 1 | SM |   |
| L-2026Q1-F02 | 2026-05-11 | 2026Q1 | F02 | RET-2026Q1-F02 | 10 | 4 | 4 | 0 | 0 | 3 | SM |   |
| L-2026Q1-F03 | 2026-05-11 | 2026Q1 | F03 | RET-2026Q1-F03 | 7 | 3 | 2 | 0 | 0 | 1 | SM |   |
| L-2026Q1-F04 | 2026-05-11 | 2026Q1 | F04 | RET-2026Q1-F04 | 8 | 3 | 4 | 1 | 0 | 0 | SM |   |
| L-2026Q1-F05 | 2026-05-11 | 2026Q1 | F05 | RET-2026Q1-F05 | 7 | 3 | 2 | 0 | 0 | 0 | SM |   |
| L-2026Q1-F06 | 2026-05-11 | 2026Q1 | F06 | RET-2026Q1-F06 | 6 | 2 | 1 | 0 | 0 | 0 | SM | Yard office says this may be their last season in the co-op. |
| L-2026Q1-F07 | 2026-05-11 | 2026Q1 | F07 | RET-2026Q1-F07 | 10 | 3 | 2 | 0 | 0 | 0 | SM |   |
| L-2026Q1-F08 | 2026-05-11 | 2026Q1 | F08 | RET-2026Q1-F08 | 8 | 4 | 3 | 0 | 0 | 2 | SM |   |

… (1 more sheets in the original file: Revision\_Log)
