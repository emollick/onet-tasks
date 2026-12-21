# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Spring\_2026\_Purchase\_Orders.xlsx

[Open the file](output/Spring_2026_Purchase_Orders.xlsx) · Excel workbook, 54 KB

**Sheet: PO list**

| Spring 2026 parts, stock and tools: PO list |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Tamarack Ridge and Willow Fork. All POs dated Thursday, February 12, 2026. |   |   |   |   |   |   |   |   |
| PO no. | Supplier | What is on it | Lines | Goods total | Freight | PO total | Who signs | Last day to release |
| 26-0147 | Lakeshore Lubricants &amp; Fluids, Inc. | Gear and hydraulic oil, greases, coolant | 14 | 55589 | 0 | 55589 | Teresa Phillips, General Manager | 2026-02-23 |
| 26-0148 | Midland Filtration Supply Co. | Filters, breathers, filter mats | 10 | 8218.5 | 95 | 8313.5 | Luz Ivanova, Wind Operations Manager | 2026-03-02 |
| 26-0149 | Corvane Wind Parts, LLC | Pitch and UPS batteries, brushes, bladders, spares | 9 | 33811 | 310 | 34121 | Bruce Mendoza, Director of Generation | 2026-02-16 |
| 26-0150 | Prairie Turbine Supply | Tamarack generator phase brushes | 1 | 5249 | 65 | 5314 | Luz Ivanova, Wind Operations Manager | 2026-03-09 |
| 26-0151 | Dane Industrial Supply | Sample kits, wipes, pads, cleaner, electrical | 14 | 5170.7 | 0 | 5170.7 | Luz Ivanova, Wind Operations Manager | 2026-03-02 |
| 26-0152 | Northgate Tool &amp; Calibration, Inc. | Torque wrenches and tools | 9 | 2958 | 45 | 3003 | Luz Ivanova, Wind Operations Manager | 2026-03-09 |
| 26-0153 | Upper Midwest Height Safety | Harnesses, climb gear, rescue kit, gloves | 12 | 6326 | 0 | 6326 | Luz Ivanova, Wind Operations Manager | 2026-03-02 |
| Total |   |   | 69 | 117322 | 515 | 117837 |   |   |
| Last day to release: PO date that still meets the earliest service or tool need date at the listed lead time. Shelf restock lines are not in it. |   |   |   |   |   |   |   |   |
| Before release |   |   |   |   |   |   |   |   |
| 26-0149 Corvane |   | Pitch batteries take 8 weeks. Released Feb 12 they land Apr 9; they are needed Apr 13. The PO has to be out by Monday, Feb 16. |   |   |   |   |   |   |
| 26-0150 Prairie |   | Second choice for BRS-3001 phase brushes. Corvane takes 7 weeks and would land Apr 2, after the Mar 23 need date. Costs \$616 more, freight included. |   |   |   |   |   |   |
| Open POs |   | The quantities count on parts still due: 10 filters on back order from Midland (25-0912, Feb 27), 10 grease sample kits from Dane (25-0938, Mar 6), 3 hub hose kits (26-0031, Mar 13), 2 yaw seal kits (26-0058, Feb 20) and 2 pitch encoders (25-0887, Mar 20). |   |   |   |   |   |   |
| Tamarack drums |   | With the 5 ordered there will be 6 drums of gear oil on site (1,248 L). Site max is 832 L. Need date is Apr 20; the first oil change is the week of May 4. |   |   |   |   |   |   |
| Borescope |   | On hold per the tool list, so not ordered. |   |   |   |   |   |   |

**Sheet: Quantities**

| Spring 2026 parts order: how each quantity was worked out |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Available = on hand (Feb 6 count) - lots going out of date before the last service day - allocated + outstanding on open POs (Feb 9). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Service parts: order plan needs + min - available. Other stock: only if available is at or below min, order back up to max. Tools and climb gear: as requested. Round up to full packs at each site. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Every item counted is listed, including those with nothing to order. Shaded = on a PO. If you correct a number here, the packs recalculate, but the PO tabs are typed and need the same change. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tamarack Ridge (TR), to check: Julie Russell |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| AN (12) | T01, T02, T05, T07, T09, T10, T13, T15, T16, T18, T19, T21 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SA (10) | T03, T04, T06, T08, T11, T12, T14, T17, T20, T22 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| BATT (8) | T10, T11, T12, T14, T15, T18, T20, T21 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| GBO (3) | T13, T16, T19 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Last service day: May 29 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Service parts, charge code TR-26S |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item no. | Description | Bin | UoM | SA each | AN each | BATT each | GBO each | Plan needs | Min | Max | On hand | Out of date | Allocated | On open POs | Available |
|   | Turbines getting this service |   |   | 10 | 12 | 8 | 3 |   |   |   |   |   |   |   |   |
| BAT-4001 | Pitch battery box, VRLA, pre-wired, one per axis | C-03 | EA |   |   | 3 |   | 24 | 3 | 27 | 4 |   | 1 |   | 3 |
| BRS-3001 | Generator phase brush, 1.6 DFIG | B-01 | EA | 3 | 12 |   |   | 174 | 12 | 180 | 14 |   |   |   | 14 |
| BRS-3003 | Shaft grounding brush, 1.6 DFIG | B-01 | EA |   | 2 |   |   | 24 | 4 | 24 | 6 |   |   |   | 6 |
| CNS-5001 | Oil sample kit, bottle/tube/label | D-01 | EA | 1 | 1 |   | 1 | 25 | 5 | 40 | 12 |   |   |   | 12 |
| CNS-5003 | Grease sample kit, main bearing | D-01 | EA |   | 1 |   |   | 12 | 4 | 20 | 0 |   |   | 10 | 10 |
| CNS-5006 | Torque marking pen, yellow | D-02 | EA | 1 | 1 |   |   | 22 | 6 | 36 | 30 |   |   |   | 30 |
| CNS-5008 | Lint-free wipes, box of 100 | D-02 | BOX | 1 | 2 |   |   | 34 | 6 | 40 | 12 |   |   |   | 12 |
| CNS-5009 | Oil absorbent pads, bale | D-04 | BALE |   | 1 |   | 3 | 21 | 4 | 24 | 6 |   |   |   | 6 |
| CNS-5014 | Electrical contact/slip ring cleaner, aerosol | Flam cab | CAN | 1 | 2 |   |   | 34 | 12 | 48 | 22 |   |   |   | 22 |
| FLT-2010 | Gearbox inline filter element, dual stage 10/50 µm | A-01 | EA |   | 1 |   |   | 12 | 2 | 14 | 4 |   |   |   | 4 |
| FLT-2012 | Gearbox offline filter element, 3 µm | A-01 | EA |   | 1 |   |   | 12 | 2 | 14 | 3 |   |   | 6 | 9 |
| FLT-2015 | Gearbox desiccant breather | A-02 | EA |   | 1 |   |   | 12 | 2 | 14 | 9 |   | 1 |   | 8 |
| FLT-2020 | Rotor brake HPU filter element | A-02 | EA |   | 1 |   |   | 12 | 2 | 16 | 16 |   |   |   | 16 |
| FLT-2031 | Converter cabinet filter mat, set | A-04 | SET | 1 | 1 |   |   | 22 | 4 | 25 | 5 |   |   |   | 5 |
| FLT-2034 | Tower door filter mat, 592 x 592 mm, G4 | A-05 | EA | 2 | 2 |   |   | 44 | 8 | 48 | 18 |   |   |   | 18 |
| LUB-1001 | Gear oil, Mobil SHC Gear 320 WT, drums (oil change) | Oil rm | L |   |   |   | 380 | 1140 | 0 | 832 | 208 |   |   |   | 208 |
| LUB-1002 | Gear oil, Mobil SHC Gear 320 WT, pails (top-up) | Oil rm | L | 5 | 5 |   |   | 110 | 40 | 160 | 60 |   | 20 |   | 40 |
| LUB-1010 | Main bearing grease, Mobil SHC Grease 460 WT | Oil rm | KG | 4 | 6 |   |   | 112 | 16 | 128 | 32 | 16 |   |   | 16 |
| LUB-1014 | Generator bearing grease, Klüberplex BEM 41-132, 400 g cartridge | Oil rm | CTG | 2 | 2 |   |   | 44 | 6 | 60 | 10 |   | 2 |   | 8 |
| LUB-1016 | Blade bearing grease, Fuchs gleitmo 585 K | Oil rm | KG | 6 | 9 |   |   | 168 | 25 | 200 | 50 | 25 |   |   | 25 |
| LUB-1018 | Open gear lubricant, yaw/pitch teeth, 400 ml spray | Flam cab | CAN | 2 | 3 |   |   | 56 | 12 | 72 | 11 |   |   |   | 11 |
| LUB-1060 | Converter coolant, 50/50 premix | Oil rm | L |   | 4 |   |   | 48 | 20 | 60 | 40 |   |   |   | 40 |
| Other stock, charge code TR-STK |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item no. | Description | Bin | UoM |   |   |   |   |   | Min | Max | On hand | Out of date | Allocated | On open POs | Available |
| ELC-7001 | Contactor, yaw motor, 3-pole, 24 VDC coil | E-01 | EA |   |   |   |   |   | 2 | 6 | 2 |   |   |   | 2 |
| ELC-7002 | Contactor, aux, 4-pole, 24 VDC coil | E-01 | EA |   |   |   |   |   | 3 | 8 | 7 |   |   |   | 7 |
| ELC-7004 | Fuse, NH00 gG 125 A | E-02 | EA |   |   |   |   |   | 6 | 18 | 14 |   |   |   | 14 |
| ELC-7006 | Surge arrester module, 690 V | E-02 | EA |   |   |   |   |   | 2 | 6 | 4 |   |   |   | 4 |
| ELC-7010 | Encoder, pitch motor | E-04 | EA |   |   |   |   |   | 2 | 4 | 1 |   |   | 2 | 3 |
| ELC-7012 | Encoder, generator speed | E-04 | EA |   |   |   |   |   | 1 | 3 | 2 |   |   |   | 2 |
| ELC-7015 | IGBT gate driver board | E-05 | EA |   |   |   |   |   | 1 | 3 | 3 |   | 1 |   | 2 |
| ELC-7125 | Aviation light, L-864 LED, red | E-07 | EA |   |   |   |   |   | 1 | 3 | 2 |   |   |   | 2 |
| MEC-7301 | Rotor brake pad set | G-01 | SET |   |   |   |   |   | 2 | 4 | 1 |   |   |   | 1 |
| MEC-7304 | Yaw brake friction pad | G-01 | EA |   |   |   |   |   | 4 | 12 | 9 |   |   |   | 9 |
| MEC-7308 | Yaw drive output seal kit | G-02 | EA |   |   |   |   |   | 1 | 3 | 1 |   |   | 2 | 3 |
| MEC-7310 | Coupling link pack, high speed shaft | G-03 | SET |   |   |   |   |   | 1 | 2 | 2 |   |   |   | 2 |
| SEN-7203 | Anemometer, ultrasonic, heated | F-01 | EA |   |   |   |   |   | 1 | 3 | 2 |   | 1 |   | 1 |
| SEN-7205 | Wind vane, heated | F-01 | EA |   |   |   |   |   | 1 | 3 | 3 |   |   |   | 3 |
| SEN-7210 | PT100 sensor, gearbox bearing | F-02 | EA |   |   |   |   |   | 2 | 6 | 4 |   |   |   | 4 |
| SEN-7215 | Cable twist sensor | F-02 | EA |   |   |   |   |   | 1 | 2 | 2 |   |   |   | 2 |
| Tools and climb gear, charge code TR-TLS |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item no. | Description |   | UoM |   |   |   |   |   |   |   |   |   |   |   |   |
| PPE-9001 | Tower climbing harness, wind energy, size S |   | EA |   |   |   |   |   |   |   |   |   |   |   |   |
| PPE-9002 | Tower climbing harness, wind energy, size M |   | EA |   |   |   |   |   |   |   |   |   |   |   |   |
| PPE-9003 | Tower climbing harness, wind energy, size L |   | EA |   |   |   |   |   |   |   |   |   |   |   |   |
| PPE-9010 | Twin-leg lanyard, energy absorbing, tower hooks |   | EA |   |   |   |   |   |   |   |   |   |   |   |   |
| PPE-9012 | Work positioning lanyard, adjustable, 2 m |   | EA |   |   |   |   |   |   |   |   |   |   |   |   |

… (67 more rows and more columns in the original file)

**Sheet: 26-0147 Lakeshore**

| Four Lakes Municipal Power Agency |   |   |   |   |   |   |   | PURCHASE ORDER |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 2217 Perrin Commons, Suite 300, Madison, WI 53718  \|  608-555-0118  \|  purchasing@fourlakesmpa.org |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | PO no. | 26-0147 |   |
| Supplier |   | Lakeshore Lubricants &amp; Fluids, Inc. |   |   |   |   |   | PO date | 2026-02-12 |   |
|   |   | 2960 Calumet Drive |   |   |   |   |   | Agreement no. | PA-24-011 |   |
|   |   | Sheboygan, WI 53083 |   |   |   |   |   | Terms | Net 30 |   |
| Contact / email |   | Order Desk, orders@lakeshorelube.com |   |   |   |   |   |   |   |   |
| Deliver to |   | TR   Tamarack Ridge Wind Farm O&amp;M, 4310 County Road ZZ, Dodgeville, WI 53533. Julie Russell, 608-555-0142 |   |   |   |   |   |   |   |   |
|   |   | WF   Willow Fork Wind Farm O&amp;M, W7185 Fenner Road, Rio, WI 53960. Terry Garcia, 920-555-0167 |   |   |   |   |   |   |   |   |
| Line | Deliver to | Our item no. | Supplier part no. | Description | Pack | Qty (packs) | Price per pack | Extended | Need on site | Charge code |
| 1 | TR | LUB-1001 | MSG320WT-208 | Gear oil, Mobil SHC Gear 320 WT, drums (oil change) | Drum 208 L | 5 | 4180 | 20900 | 2026-04-20 | TR-26S |
| 2 | TR | LUB-1002 | MSG320WT-20 | Gear oil, Mobil SHC Gear 320 WT, pails (top-up) | Pail 20 L | 6 | 438 | 2628 | 2026-03-23 | TR-26S |
| 3 | TR | LUB-1010 | MSHC460WT-16 | Main bearing grease, Mobil SHC Grease 460 WT | Pail 16 kg | 7 | 412 | 2884 | 2026-03-23 | TR-26S |
| 4 | TR | LUB-1014 | KP-BEM41132-C12 | Generator bearing grease, Klüberplex BEM 41-132, 400 g cartridge | Case of 12 | 4 | 398 | 1592 | 2026-03-23 | TR-26S |
| 5 | TR | LUB-1016 | FG585K-25 | Blade bearing grease, Fuchs gleitmo 585 K | Pail 25 kg | 7 | 845 | 5915 | 2026-03-23 | TR-26S |
| 6 | TR | LUB-1018 | OGL-400-C12 | Open gear lubricant, yaw/pitch teeth, 400 ml spray | Case of 12 | 5 | 198 | 990 | 2026-03-23 | TR-26S |
| 7 | TR | LUB-1060 | CCP-5050-20 | Converter coolant, 50/50 premix | Pail 20 L | 2 | 96 | 192 | 2026-03-23 | TR-26S |
| 8 | WF | LUB-1003 | CO-X320-20 | Gear oil, Castrol Optigear Synthetic X 320, pails (top-up) | Pail 20 L | 4 | 462 | 1848 | 2026-04-20 | WF-26S |
| 9 | WF | LUB-1014 | KP-BEM41132-C12 | Generator bearing grease, Klüberplex BEM 41-132, 400 g cartridge | Case of 12 | 2 | 398 | 796 | 2026-04-20 | WF-26S |
| 10 | WF | LUB-1018 | OGL-400-C12 | Open gear lubricant, yaw/pitch teeth, 400 ml spray | Case of 12 | 2 | 198 | 396 | 2026-04-20 | WF-26S |
| 11 | WF | LUB-1040 | SKF-LGWM1-18 | Main bearing grease, SKF LGWM 1 | Pail 18 kg | 4 | 348 | 1392 | 2026-04-20 | WF-26S |
| 12 | WF | LUB-1042 | KP-BEM41141-25 | Blade bearing grease, Klüberplex BEM 41-141 | Pail 25 kg | 4 | 915 | 3660 | 2026-04-20 | WF-26S |
| 13 | WF | LUB-1050 | MSHC524-20 | Hydraulic oil, Mobil SHC 524, pails (top-up) | Pail 20 L | 2 | 318 | 636 | 2026-04-20 | WF-26S |
| 14 | WF | LUB-1051 | MSHC524-208 | Hydraulic oil, Mobil SHC 524, drums (oil change) | Drum 208 L | 4 | 2940 | 11760 | 2026-05-04 | WF-26S |
| 15 |   |   |   |   |   |   |   |   |   |   |
| 16 |   |   |   |   |   |   |   |   |   |   |
| 17 |   |   |   |   |   |   |   |   |   |   |
| 18 |   |   |   |   |   |   |   |   |   |   |
| 19 |   |   |   |   |   |   |   |   |   |   |
| 20 |   |   |   |   |   |   |   |   |   |   |
| 21 |   |   |   |   |   |   |   |   |   |   |
| 22 |   |   |   |   |   |   |   |   |   |   |
| 23 |   |   |   |   |   |   |   |   |   |   |
| 24 |   |   |   |   |   |   |   |   |   |   |
| Notes to supplier |   |   |   |   |   |   | Goods total | 55589 |   |   |
| Deliver Monday to Thursday, 7 a.m. to 3 p.m., with 24 hours' notice to the site contact. Ship each line to the site in the "Deliver to" column.<br>Oils and greases: at least 12 months' shelf life left on delivery. Lot number and SDS with each shipment.<br>Liftgate truck for drums.<br>Freight … |   |   |   |   |   |   | Freight | 0 |   |   |
|   |   |   |   |   |   |   | Sales tax | Exempt |   |   |
|   |   |   |   |   |   |   | PO total | 55589 |   |   |
|   |   |   |   |   |   |   | Wisconsin tax exempt, CES 008-0000471926 |   |   |   |
| Prepared by |   |   |   |   | Date |   |   |   |   |   |
| Approver (name, title) |   |   | Teresa Phillips, General Manager |   | Date |   |   |   |   |   |
| Signature |   |   |   |   | Date |   |   |   |   |   |
| Form PUR-02, rev. 1/2025. PO number must appear on packing slips and invoices. Send invoices to ap@fourlakesmpa.org. |   |   |   |   |   |   |   |   |   |   |

**Sheet: 26-0148 Midland**

| Four Lakes Municipal Power Agency |   |   |   |   |   |   |   | PURCHASE ORDER |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 2217 Perrin Commons, Suite 300, Madison, WI 53718  \|  608-555-0118  \|  purchasing@fourlakesmpa.org |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | PO no. | 26-0148 |   |
| Supplier |   | Midland Filtration Supply Co. |   |   |   |   |   | PO date | 2026-02-12 |   |
|   |   | 815 Harrison Avenue |   |   |   |   |   | Agreement no. | PA-25-004 |   |
|   |   | Rockford, IL 61104 |   |   |   |   |   | Terms | Net 30 |   |
| Contact / email |   | K. Brandt, Inside Sales; sales@midlandfiltration.com |   |   |   |   |   |   |   |   |
| Deliver to |   | TR   Tamarack Ridge Wind Farm O&amp;M, 4310 County Road ZZ, Dodgeville, WI 53533. Julie Russell, 608-555-0142 |   |   |   |   |   |   |   |   |
|   |   | WF   Willow Fork Wind Farm O&amp;M, W7185 Fenner Road, Rio, WI 53960. Terry Garcia, 920-555-0167 |   |   |   |   |   |   |   |   |
| Line | Deliver to | Our item no. | Supplier part no. | Description | Pack | Qty (packs) | Price per pack | Extended | Need on site | Charge code |
| 1 | TR | FLT-2010 | MF-1300R-1050 | Gearbox inline filter element, dual stage 10/50 µm | Each | 10 | 186 | 1860 | 2026-03-23 | TR-26S |
| 2 | TR | FLT-2012 | MF-OL2727-03 | Gearbox offline filter element, 3 µm | Each | 5 | 142 | 710 | 2026-03-23 | TR-26S |
| 3 | TR | FLT-2015 | MF-DB109 | Gearbox desiccant breather | Case of 4 | 2 | 248 | 496 | 2026-03-23 | TR-26S |
| 4 | TR | FLT-2031 | MF-CAB-SET5 | Converter cabinet filter mat, set | Pack of 5 sets | 5 | 117.5 | 587.5 | 2026-03-23 | TR-26S |
| 5 | TR | FLT-2034 | MF-G4-592-12 | Tower door filter mat, 592 x 592 mm, G4 | Carton of 12 | 3 | 86.4 | 259.2 | 2026-03-23 | TR-26S |
| 6 | WF | FLT-2110 | MF-V1700R-1050 | Gear oil inline filter element, V100 | Each | 8 | 228 | 1824 | 2026-04-20 | WF-26S |
| 7 | WF | FLT-2112 | MF-OL2754-03 | Gear oil offline filter element, V100 | Each | 5 | 167 | 835 | 2026-04-20 | WF-26S |
| 8 | WF | FLT-2120 | MF-0280D-005 | Hydraulic pressure filter element, pitch HPU | Each | 8 | 94 | 752 | 2026-04-20 | WF-26S |
| 9 | WF | FLT-2121 | MF-0160R-003B | Hydraulic offline filter element, pitch HPU | Each | 10 | 71 | 710 | 2026-04-20 | WF-26S |
| 10 | WF | FLT-2131 | MF-G3-V100-12 | Generator cooling air filter mat, V100 | Carton of 12 | 2 | 92.4 | 184.8 | 2026-04-20 | WF-26S |
| 11 |   |   |   |   |   |   |   |   |   |   |
| 12 |   |   |   |   |   |   |   |   |   |   |
| 13 |   |   |   |   |   |   |   |   |   |   |
| 14 |   |   |   |   |   |   |   |   |   |   |
| 15 |   |   |   |   |   |   |   |   |   |   |
| 16 |   |   |   |   |   |   |   |   |   |   |
| 17 |   |   |   |   |   |   |   |   |   |   |
| 18 |   |   |   |   |   |   |   |   |   |   |
| 19 |   |   |   |   |   |   |   |   |   |   |
| 20 |   |   |   |   |   |   |   |   |   |   |
| 21 |   |   |   |   |   |   |   |   |   |   |
| 22 |   |   |   |   |   |   |   |   |   |   |
| 23 |   |   |   |   |   |   |   |   |   |   |
| 24 |   |   |   |   |   |   |   |   |   |   |
| Notes to supplier |   |   |   |   |   |   | Goods total | 8218.5 |   |   |
| Deliver Monday to Thursday, 7 a.m. to 3 p.m., with 24 hours' notice to the site contact. Ship each line to the site in the "Deliver to" column. |   |   |   |   |   |   | Freight | 95 |   |   |
|   |   |   |   |   |   |   | Sales tax | Exempt |   |   |
|   |   |   |   |   |   |   | PO total | 8313.5 |   |   |
|   |   |   |   |   |   |   | Wisconsin tax exempt, CES 008-0000471926 |   |   |   |
| Prepared by |   |   |   |   | Date |   |   |   |   |   |
| Approver (name, title) |   |   | Luz Ivanova, Wind Operations Manager |   | Date |   |   |   |   |   |
| Signature |   |   |   |   | Date |   |   |   |   |   |
| Form PUR-02, rev. 1/2025. PO number must appear on packing slips and invoices. Send invoices to ap@fourlakesmpa.org. |   |   |   |   |   |   |   |   |   |   |

**Sheet: 26-0149 Corvane**

| Four Lakes Municipal Power Agency |   |   |   |   |   |   |   | PURCHASE ORDER |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 2217 Perrin Commons, Suite 300, Madison, WI 53718  \|  608-555-0118  \|  purchasing@fourlakesmpa.org |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | PO no. | 26-0149 |   |
| Supplier |   | Corvane Wind Parts, LLC |   |   |   |   |   | PO date | 2026-02-12 |   |
|   |   | 5520 NE Delaware Avenue |   |   |   |   |   | Agreement no. | PA-25-009 |   |
|   |   | Ankeny, IA 50021 |   |   |   |   |   | Terms | Net 45 |   |
| Contact / email |   | Parts Desk, parts@corvanewind.com |   |   |   |   |   |   |   |   |
| Deliver to |   | TR   Tamarack Ridge Wind Farm O&amp;M, 4310 County Road ZZ, Dodgeville, WI 53533. Julie Russell, 608-555-0142 |   |   |   |   |   |   |   |   |
|   |   | WF   Willow Fork Wind Farm O&amp;M, W7185 Fenner Road, Rio, WI 53960. Terry Garcia, 920-555-0167 |   |   |   |   |   |   |   |   |
| Line | Deliver to | Our item no. | Supplier part no. | Description | Pack | Qty (packs) | Price per pack | Extended | Need on site | Charge code |
| 1 | TR | BAT-4001 | CV-PBX-1600 | Pitch battery box, VRLA, pre-wired, one per axis | Each | 24 | 748 | 17952 | 2026-04-13 | TR-26S |
| 2 | TR | BRS-3003 | CV-GB16-GR2 | Shaft grounding brush, 1.6 DFIG | Pair | 11 | 57 | 627 | 2026-03-23 | TR-26S |
| 3 | TR | MEC-7301 | CV-RBP-16 | Rotor brake pad set | Set | 3 | 428 | 1284 | 2026-03-12 | TR-STK |
| 4 | TR | SEN-7203 | CV-USA-H2 | Anemometer, ultrasonic, heated | Each | 2 | 1845 | 3690 | 2026-03-26 | TR-STK |
| 5 | WF | ACC-4101 | CV-ABK-V100 | Blade accumulator bladder kit | Each | 9 | 338 | 3042 | 2026-05-04 | WF-26S |
| 6 | WF | BAT-4110 | CV-UPS-V100 | Controller UPS battery set | Set | 5 | 264 | 1320 | 2026-04-27 | WF-26S |
| 7 | WF | BRS-3101 | CV-V100-PH6 | Generator phase brush, V100 | Box of 6 | 16 | 183 | 2928 | 2026-04-20 | WF-26S |
| 8 | WF | BRS-3103 | CV-V100-GR2 | Shaft grounding brush, V100 | Pair | 8 | 61 | 488 | 2026-04-20 | WF-26S |
| 9 | WF | HYD-7402 | CV-PV-V100 | Proportional valve, blade pitch | Each | 1 | 2480 | 2480 | 2026-04-09 | WF-STK |
| 10 |   |   |   |   |   |   |   |   |   |   |
| 11 |   |   |   |   |   |   |   |   |   |   |
| 12 |   |   |   |   |   |   |   |   |   |   |
| 13 |   |   |   |   |   |   |   |   |   |   |
| 14 |   |   |   |   |   |   |   |   |   |   |
| 15 |   |   |   |   |   |   |   |   |   |   |
| 16 |   |   |   |   |   |   |   |   |   |   |
| 17 |   |   |   |   |   |   |   |   |   |   |
| 18 |   |   |   |   |   |   |   |   |   |   |
| 19 |   |   |   |   |   |   |   |   |   |   |
| 20 |   |   |   |   |   |   |   |   |   |   |
| 21 |   |   |   |   |   |   |   |   |   |   |
| 22 |   |   |   |   |   |   |   |   |   |   |
| 23 |   |   |   |   |   |   |   |   |   |   |
| 24 |   |   |   |   |   |   |   |   |   |   |
| Notes to supplier |   |   |   |   |   |   | Goods total | 33811 |   |   |
| Deliver Monday to Thursday, 7 a.m. to 3 p.m., with 24 hours' notice to the site contact. Ship each line to the site in the "Deliver to" column.<br>Batteries (BAT-4001, BAT-4110): made within three months of delivery, date code on the box. |   |   |   |   |   |   | Freight | 310 |   |   |
|   |   |   |   |   |   |   | Sales tax | Exempt |   |   |
|   |   |   |   |   |   |   | PO total | 34121 |   |   |
|   |   |   |   |   |   |   | Wisconsin tax exempt, CES 008-0000471926 |   |   |   |
| Prepared by |   |   |   |   | Date |   |   |   |   |   |
| Approver (name, title) |   |   | Bruce Mendoza, Director of Generation |   | Date |   |   |   |   |   |
| Signature |   |   |   |   | Date |   |   |   |   |   |
| Form PUR-02, rev. 1/2025. PO number must appear on packing slips and invoices. Send invoices to ap@fourlakesmpa.org. |   |   |   |   |   |   |   |   |   |   |

**Sheet: 26-0150 Prairie**

| Four Lakes Municipal Power Agency |   |   |   |   |   |   |   | PURCHASE ORDER |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 2217 Perrin Commons, Suite 300, Madison, WI 53718  \|  608-555-0118  \|  purchasing@fourlakesmpa.org |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | PO no. | 26-0150 |   |
| Supplier |   | Prairie Turbine Supply |   |   |   |   |   | PO date | 2026-02-12 |   |
|   |   | 1402 E Benson Road |   |   |   |   |   | Agreement no. | PA-25-010 |   |
|   |   | Sioux Falls, SD 57104 |   |   |   |   |   | Terms | Net 30 |   |
| Contact / email |   | Parts Counter, orders@prairieturbine.com |   |   |   |   |   |   |   |   |
| Deliver to |   | TR   Tamarack Ridge Wind Farm O&amp;M, 4310 County Road ZZ, Dodgeville, WI 53533. Julie Russell, 608-555-0142 |   |   |   |   |   |   |   |   |
|   |   | WF   Willow Fork Wind Farm O&amp;M, W7185 Fenner Road, Rio, WI 53960. Terry Garcia, 920-555-0167 |   |   |   |   |   |   |   |   |
| Line | Deliver to | Our item no. | Supplier part no. | Description | Pack | Qty (packs) | Price per pack | Extended | Need on site | Charge code |
| 1 | TR | BRS-3001 | PT-30116-BX | Generator phase brush, 1.6 DFIG | Box of 6 | 29 | 181 | 5249 | 2026-03-23 | TR-26S |
| 2 |   |   |   |   |   |   |   |   |   |   |
| 3 |   |   |   |   |   |   |   |   |   |   |
| 4 |   |   |   |   |   |   |   |   |   |   |
| 5 |   |   |   |   |   |   |   |   |   |   |
| 6 |   |   |   |   |   |   |   |   |   |   |
| 7 |   |   |   |   |   |   |   |   |   |   |
| 8 |   |   |   |   |   |   |   |   |   |   |
| 9 |   |   |   |   |   |   |   |   |   |   |
| 10 |   |   |   |   |   |   |   |   |   |   |
| 11 |   |   |   |   |   |   |   |   |   |   |
| 12 |   |   |   |   |   |   |   |   |   |   |
| 13 |   |   |   |   |   |   |   |   |   |   |
| 14 |   |   |   |   |   |   |   |   |   |   |
| 15 |   |   |   |   |   |   |   |   |   |   |
| 16 |   |   |   |   |   |   |   |   |   |   |
| 17 |   |   |   |   |   |   |   |   |   |   |
| 18 |   |   |   |   |   |   |   |   |   |   |
| 19 |   |   |   |   |   |   |   |   |   |   |
| 20 |   |   |   |   |   |   |   |   |   |   |
| 21 |   |   |   |   |   |   |   |   |   |   |
| 22 |   |   |   |   |   |   |   |   |   |   |
| 23 |   |   |   |   |   |   |   |   |   |   |
| 24 |   |   |   |   |   |   |   |   |   |   |
| Notes to supplier |   |   |   |   |   |   | Goods total | 5249 |   |   |
| Deliver Monday to Thursday, 7 a.m. to 3 p.m., with 24 hours' notice to the site contact. Ship each line to the site in the "Deliver to" column.<br>Line 1 is placed with you on lead time, to meet the 3/23/2026 need date. Our usual source is at 7 weeks. |   |   |   |   |   |   | Freight | 65 |   |   |
|   |   |   |   |   |   |   | Sales tax | Exempt |   |   |
|   |   |   |   |   |   |   | PO total | 5314 |   |   |
|   |   |   |   |   |   |   | Wisconsin tax exempt, CES 008-0000471926 |   |   |   |
| Prepared by |   |   |   |   | Date |   |   |   |   |   |
| Approver (name, title) |   |   | Luz Ivanova, Wind Operations Manager |   | Date |   |   |   |   |   |
| Signature |   |   |   |   | Date |   |   |   |   |   |
| Form PUR-02, rev. 1/2025. PO number must appear on packing slips and invoices. Send invoices to ap@fourlakesmpa.org. |   |   |   |   |   |   |   |   |   |   |

**Sheet: 26-0151 Dane**

| Four Lakes Municipal Power Agency |   |   |   |   |   |   |   | PURCHASE ORDER |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 2217 Perrin Commons, Suite 300, Madison, WI 53718  \|  608-555-0118  \|  purchasing@fourlakesmpa.org |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | PO no. | 26-0151 |   |
| Supplier |   | Dane Industrial Supply |   |   |   |   |   | PO date | 2026-02-12 |   |
|   |   | 3317 Kingsley Way |   |   |   |   |   | Agreement no. | PA-23-017 |   |
|   |   | Madison, WI 53713 |   |   |   |   |   | Terms | Net 30 |   |
| Contact / email |   | D. Haugen, Account Rep; orders@daneindustrial.com |   |   |   |   |   |   |   |   |
| Deliver to |   | TR   Tamarack Ridge Wind Farm O&amp;M, 4310 County Road ZZ, Dodgeville, WI 53533. Julie Russell, 608-555-0142 |   |   |   |   |   |   |   |   |
|   |   | WF   Willow Fork Wind Farm O&amp;M, W7185 Fenner Road, Rio, WI 53960. Terry Garcia, 920-555-0167 |   |   |   |   |   |   |   |   |
| Line | Deliver to | Our item no. | Supplier part no. | Description | Pack | Qty (packs) | Price per pack | Extended | Need on site | Charge code |
| 1 | TR | CNS-5001 | OSK-120-10 | Oil sample kit, bottle/tube/label | Box of 10 | 2 | 68.5 | 137 | 2026-03-23 | TR-26S |
| 2 | TR | CNS-5003 | GSK-05 | Grease sample kit, main bearing | Pack of 5 | 2 | 112 | 224 | 2026-03-23 | TR-26S |
| 3 | TR | CNS-5008 | LFW-100-10 | Lint-free wipes, box of 100 | Case of 10 | 3 | 134 | 402 | 2026-03-23 | TR-26S |
| 4 | TR | CNS-5009 | OAP-100H | Oil absorbent pads, bale | Bale | 19 | 58.75 | 1116.25 | 2026-03-23 | TR-26S |
| 5 | TR | CNS-5014 | ECC-15-12 | Electrical contact/slip ring cleaner, aerosol | Case of 12 | 2 | 142.8 | 285.6 | 2026-03-23 | TR-26S |
| 6 | TR | ELC-7001 | CTR-3P-40-24D | Contactor, yaw motor, 3-pole, 24 VDC coil | Each | 4 | 146 | 584 | 2026-02-26 | TR-STK |
| 7 | WF | CNS-5001 | OSK-120-10 | Oil sample kit, bottle/tube/label | Box of 10 | 2 | 68.5 | 137 | 2026-04-20 | WF-26S |
| 8 | WF | CNS-5003 | GSK-05 | Grease sample kit, main bearing | Pack of 5 | 2 | 112 | 224 | 2026-04-20 | WF-26S |
| 9 | WF | CNS-5006 | TMP-Y-12 | Torque marking pen, yellow | Box of 12 | 1 | 51 | 51 | 2026-04-20 | WF-26S |
| 10 | WF | CNS-5008 | LFW-100-10 | Lint-free wipes, box of 100 | Case of 10 | 3 | 134 | 402 | 2026-04-20 | WF-26S |
| 11 | WF | CNS-5009 | OAP-100H | Oil absorbent pads, bale | Bale | 13 | 58.75 | 763.75 | 2026-04-20 | WF-26S |
| 12 | WF | CNS-5014 | ECC-15-12 | Electrical contact/slip ring cleaner, aerosol | Case of 12 | 2 | 142.8 | 285.6 | 2026-04-20 | WF-26S |
| 13 | WF | ELC-7104 | PS-24-20-DR | Power supply, 24 VDC 20 A, DIN rail | Each | 2 | 238 | 476 | 2026-02-26 | WF-STK |
| 14 | WF | ELC-7120 | FC-1038-16-10 | Fuse, 10x38 gG 16 A 500 V | Box of 10 | 3 | 27.5 | 82.5 | 2026-02-19 | WF-STK |
| 15 |   |   |   |   |   |   |   |   |   |   |
| 16 |   |   |   |   |   |   |   |   |   |   |
| 17 |   |   |   |   |   |   |   |   |   |   |
| 18 |   |   |   |   |   |   |   |   |   |   |
| 19 |   |   |   |   |   |   |   |   |   |   |
| 20 |   |   |   |   |   |   |   |   |   |   |
| 21 |   |   |   |   |   |   |   |   |   |   |
| 22 |   |   |   |   |   |   |   |   |   |   |
| 23 |   |   |   |   |   |   |   |   |   |   |
| 24 |   |   |   |   |   |   |   |   |   |   |
| Notes to supplier |   |   |   |   |   |   | Goods total | 5170.7 |   |   |
| Deliver Monday to Thursday, 7 a.m. to 3 p.m., with 24 hours' notice to the site contact. Ship each line to the site in the "Deliver to" column.<br>Freight: delivered, no charge. |   |   |   |   |   |   | Freight | 0 |   |   |
|   |   |   |   |   |   |   | Sales tax | Exempt |   |   |
|   |   |   |   |   |   |   | PO total | 5170.7 |   |   |
|   |   |   |   |   |   |   | Wisconsin tax exempt, CES 008-0000471926 |   |   |   |
| Prepared by |   |   |   |   | Date |   |   |   |   |   |
| Approver (name, title) |   |   | Luz Ivanova, Wind Operations Manager |   | Date |   |   |   |   |   |
| Signature |   |   |   |   | Date |   |   |   |   |   |
| Form PUR-02, rev. 1/2025. PO number must appear on packing slips and invoices. Send invoices to ap@fourlakesmpa.org. |   |   |   |   |   |   |   |   |   |   |

**Sheet: 26-0152 Northgate**

| Four Lakes Municipal Power Agency |   |   |   |   |   |   |   | PURCHASE ORDER |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 2217 Perrin Commons, Suite 300, Madison, WI 53718  \|  608-555-0118  \|  purchasing@fourlakesmpa.org |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | PO no. | 26-0152 |   |
| Supplier |   | Northgate Tool &amp; Calibration, Inc. |   |   |   |   |   | PO date | 2026-02-12 |   |
|   |   | N14 W23800 Stone Ridge Drive |   |   |   |   |   | Agreement no. | PA-24-020 |   |
|   |   | Waukesha, WI 53188 |   |   |   |   |   | Terms | Net 30 |   |
| Contact / email |   | Tool Sales, sales@northgatetool.com |   |   |   |   |   |   |   |   |
| Deliver to |   | TR   Tamarack Ridge Wind Farm O&amp;M, 4310 County Road ZZ, Dodgeville, WI 53533. Julie Russell, 608-555-0142 |   |   |   |   |   |   |   |   |
|   |   | WF   Willow Fork Wind Farm O&amp;M, W7185 Fenner Road, Rio, WI 53960. Terry Garcia, 920-555-0167 |   |   |   |   |   |   |   |   |
| Line | Deliver to | Our item no. | Supplier part no. | Description | Pack | Qty (packs) | Price per pack | Extended | Need on site | Charge code |
| 1 | TR | TLS-8001 | NT-CW12-200 | Torque wrench, click, 1/2 in. drive, 40-200 Nm | Each | 1 | 318 | 318 | 2026-03-23 | TR-TLS |
| 2 | TR | TLS-8010 | NT-S1-46D | Impact socket, deep, 46 mm, 1 in. drive | Each | 2 | 64 | 128 | 2026-03-23 | TR-TLS |
| 3 | TR | TLS-8011 | NT-S1-55D | Impact socket, deep, 55 mm, 1 in. drive | Each | 2 | 79 | 158 | 2026-03-23 | TR-TLS |
| 4 | TR | TLS-8020 | NT-TH700-6 | Twin hydraulic hose, 700 bar, 6 m, with couplers | Each | 1 | 386 | 386 | 2026-03-23 | TR-TLS |
| 5 | TR | TLS-8030 | NT-GG18-K | Grease gun, cordless 18 V, with two batteries and charger | Each | 1 | 349 | 349 | 2026-03-23 | TR-TLS |
| 6 | TR | TLS-8045 | NT-BSS-K | Brush seating stone kit | Kit | 2 | 58 | 116 | 2026-03-23 | TR-TLS |
| 7 | WF | TLS-8002 | NT-CW34-750 | Torque wrench, click, 3/4 in. drive, 150-750 Nm | Each | 1 | 742 | 742 | 2026-04-20 | WF-TLS |
| 8 | WF | TLS-8030 | NT-GG18-K | Grease gun, cordless 18 V, with two batteries and charger | Each | 1 | 349 | 349 | 2026-04-20 | WF-TLS |
| 9 | WF | TLS-8040 | NT-DMM-1000 | Multimeter, true RMS, CAT III 1000 V / CAT IV 600 V | Each | 1 | 412 | 412 | 2026-04-20 | WF-TLS |
| 10 |   |   |   |   |   |   |   |   |   |   |
| 11 |   |   |   |   |   |   |   |   |   |   |
| 12 |   |   |   |   |   |   |   |   |   |   |
| 13 |   |   |   |   |   |   |   |   |   |   |
| 14 |   |   |   |   |   |   |   |   |   |   |
| 15 |   |   |   |   |   |   |   |   |   |   |
| 16 |   |   |   |   |   |   |   |   |   |   |
| 17 |   |   |   |   |   |   |   |   |   |   |
| 18 |   |   |   |   |   |   |   |   |   |   |
| 19 |   |   |   |   |   |   |   |   |   |   |
| 20 |   |   |   |   |   |   |   |   |   |   |
| 21 |   |   |   |   |   |   |   |   |   |   |
| 22 |   |   |   |   |   |   |   |   |   |   |
| 23 |   |   |   |   |   |   |   |   |   |   |
| 24 |   |   |   |   |   |   |   |   |   |   |
| Notes to supplier |   |   |   |   |   |   | Goods total | 2958 |   |   |
| Deliver Monday to Thursday, 7 a.m. to 3 p.m., with 24 hours' notice to the site contact. Ship each line to the site in the "Deliver to" column.<br>Torque wrenches (TLS-8001, TLS-8002): calibration certificate with each, traceable to NIST. |   |   |   |   |   |   | Freight | 45 |   |   |
|   |   |   |   |   |   |   | Sales tax | Exempt |   |   |
|   |   |   |   |   |   |   | PO total | 3003 |   |   |
|   |   |   |   |   |   |   | Wisconsin tax exempt, CES 008-0000471926 |   |   |   |
| Prepared by |   |   |   |   | Date |   |   |   |   |   |
| Approver (name, title) |   |   | Luz Ivanova, Wind Operations Manager |   | Date |   |   |   |   |   |
| Signature |   |   |   |   | Date |   |   |   |   |   |
| Form PUR-02, rev. 1/2025. PO number must appear on packing slips and invoices. Send invoices to ap@fourlakesmpa.org. |   |   |   |   |   |   |   |   |   |   |

**Sheet: 26-0153 Height Safety**

| Four Lakes Municipal Power Agency |   |   |   |   |   |   |   | PURCHASE ORDER |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 2217 Perrin Commons, Suite 300, Madison, WI 53718  \|  608-555-0118  \|  purchasing@fourlakesmpa.org |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | PO no. | 26-0153 |   |
| Supplier |   | Upper Midwest Height Safety |   |   |   |   |   | PO date | 2026-02-12 |   |
|   |   | 2125 Truax Boulevard |   |   |   |   |   | Agreement no. | PA-25-013 |   |
|   |   | Eau Claire, WI 54703 |   |   |   |   |   | Terms | Net 30 |   |
| Contact / email |   | S. Lindahl, Sales; orders@umheightsafety.com |   |   |   |   |   |   |   |   |
| Deliver to |   | TR   Tamarack Ridge Wind Farm O&amp;M, 4310 County Road ZZ, Dodgeville, WI 53533. Julie Russell, 608-555-0142 |   |   |   |   |   |   |   |   |
|   |   | WF   Willow Fork Wind Farm O&amp;M, W7185 Fenner Road, Rio, WI 53960. Terry Garcia, 920-555-0167 |   |   |   |   |   |   |   |   |
| Line | Deliver to | Our item no. | Supplier part no. | Description | Pack | Qty (packs) | Price per pack | Extended | Need on site | Charge code |
| 1 | TR | PPE-9001 | UH-WH-S | Tower climbing harness, wind energy, size S | Each | 1 | 438 | 438 | 2026-03-23 | TR-TLS |
| 2 | TR | PPE-9002 | UH-WH-M | Tower climbing harness, wind energy, size M | Each | 1 | 438 | 438 | 2026-03-23 | TR-TLS |
| 3 | TR | PPE-9003 | UH-WH-L | Tower climbing harness, wind energy, size L | Each | 1 | 438 | 438 | 2026-03-23 | TR-TLS |
| 4 | TR | PPE-9010 | UH-TL-6 | Twin-leg lanyard, energy absorbing, tower hooks | Each | 2 | 226 | 452 | 2026-03-23 | TR-TLS |
| 5 | TR | PPE-9012 | UH-PL-2 | Work positioning lanyard, adjustable, 2 m | Each | 2 | 134 | 268 | 2026-03-23 | TR-TLS |
| 6 | TR | PPE-9015 | UH-CG-8 | Cable grab, 8 mm wire rope | Each | 2 | 372 | 744 | 2026-03-23 | TR-TLS |
| 7 | TR | PPE-9020 | UH-HL-2 | Climbing helmet, chin strap, ANSI Type II | Each | 2 | 118 | 236 | 2026-03-23 | TR-TLS |
| 8 | TR | PPE-9030 | UH-GL-A4-L | Gloves, cut level A4, size L | Pack of 12 pair | 1 | 129 | 129 | 2026-03-23 | TR-TLS |
| 9 | WF | PPE-9003 | UH-WH-L | Tower climbing harness, wind energy, size L | Each | 1 | 438 | 438 | 2026-04-20 | WF-TLS |
| 10 | WF | PPE-9010 | UH-TL-6 | Twin-leg lanyard, energy absorbing, tower hooks | Each | 1 | 226 | 226 | 2026-04-20 | WF-TLS |
| 11 | WF | PPE-9026 | UH-ER-110 | Evacuation and rescue kit, 110 m rope | Each | 1 | 2390 | 2390 | 2026-04-20 | WF-TLS |
| 12 | WF | PPE-9030 | UH-GL-A4-L | Gloves, cut level A4, size L | Pack of 12 pair | 1 | 129 | 129 | 2026-04-20 | WF-TLS |
| 13 |   |   |   |   |   |   |   |   |   |   |
| 14 |   |   |   |   |   |   |   |   |   |   |
| 15 |   |   |   |   |   |   |   |   |   |   |
| 16 |   |   |   |   |   |   |   |   |   |   |
| 17 |   |   |   |   |   |   |   |   |   |   |
| 18 |   |   |   |   |   |   |   |   |   |   |
| 19 |   |   |   |   |   |   |   |   |   |   |
| 20 |   |   |   |   |   |   |   |   |   |   |
| 21 |   |   |   |   |   |   |   |   |   |   |
| 22 |   |   |   |   |   |   |   |   |   |   |
| 23 |   |   |   |   |   |   |   |   |   |   |
| 24 |   |   |   |   |   |   |   |   |   |   |
| Notes to supplier |   |   |   |   |   |   | Goods total | 6326 |   |   |
| Deliver Monday to Thursday, 7 a.m. to 3 p.m., with 24 hours' notice to the site contact. Ship each line to the site in the "Deliver to" column.<br>Harnesses, lanyards, cable grabs and rescue kits: made within 12 months of delivery, with inspection card and manual.<br>Freight waived, goods total is … |   |   |   |   |   |   | Freight | 0 |   |   |
|   |   |   |   |   |   |   | Sales tax | Exempt |   |   |
|   |   |   |   |   |   |   | PO total | 6326 |   |   |
|   |   |   |   |   |   |   | Wisconsin tax exempt, CES 008-0000471926 |   |   |   |
| Prepared by |   |   |   |   | Date |   |   |   |   |   |
| Approver (name, title) |   |   | Luz Ivanova, Wind Operations Manager |   | Date |   |   |   |   |   |
| Signature |   |   |   |   | Date |   |   |   |   |   |
| Form PUR-02, rev. 1/2025. PO number must appear on packing slips and invoices. Send invoices to ap@fourlakesmpa.org. |   |   |   |   |   |   |   |   |   |   |
