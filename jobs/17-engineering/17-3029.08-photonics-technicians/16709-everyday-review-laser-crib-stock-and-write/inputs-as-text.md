# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LM-WI-022\_laser\_crib\_review\_and\_ordering.docx

[Open the file](inputs/LM-WI-022_laser_crib_review_and_ordering.docx) · Word document, 38 KB

#### Laser Crib: Monthly Stock Review and Ordering

Owner: D. Pena, Laser Maintenance. Approved: E. Kennedy, Maintenance Manager.

##### 1. Calendar

1.1 The crib is counted on the Friday before the review. PRs are due to Purchasing by noon Wednesday. POs go out Thursday.

1.2 PO dates for the rest of 2026: 22 October, 19 November, 17 December.

##### 2. Usable stock

2.1 Book the count as counted, then take out what cannot be used: damaged, used, or dried-out parts, and dated stock that expires before the next PO date.

2.2 Variance is usable stock minus book. Put R in the Flag column where it is 10% of book or more and \$100 or more. Give the reason in Remarks if the count sheet has one. If not, write "recount". Order from the count in either case.

##### 3. Position

3.1 Position = usable stock + balance still to come on open POs. Cancelled and closed lines do not count.

##### 4. Class MM items (min/max)

4.1 If Position is at or below Min, order up to Max. If it is above Min, order nothing.

##### 5. Class RD items (run-driven: lamps, seal kits, PM parts)

5.1 Cover date = next PO date + the vendor's standard lead time for that part. Anything needed on or before the cover date has to be on this order, because next month's order cannot arrive in time.

5.2 Need = lamp changes and PM kits falling from the count to the cover date, worked from the run plan and PM schedule.

5.3 Order quantity = Need + Spare hold - Position. If that is zero or less, order nothing.

5.4 Lamps never run past the service limit. If the week's planned shots would take a lamp over it, the change is done on the Monday of that week, before the shift, and the count starts again from zero. Shots = beam-on hours x 3,600 x rep rate.

5.5 Lamps are always changed as a full set. A lamp seal kit goes in with every change.

##### 6. Choosing the part

6.1 Order the current part number on the vendor's price sheet. Where a part has been superseded or the vendor has changed, update Vendor and Vendor P/N in the stock record.

6.2 A replacement optic must match the old one on substrate, shape, diameter, focal length, edge thickness, coating and wavelength. No upgrades and no "close enough".

##### 7. Pack sizes and price breaks

7.1 Round up to whole packs and to the vendor's minimum quantity.

7.2 If the next price break makes the line cost less in total than the quantity needed, order the break quantity, even if that goes over Max. Do not do this with dated stock.

##### 8. Purchase requisitions

8.1 One PR per vendor on form PUR-07. Take the next number in the PR log and add the PR to the log with status "Submitted". The PR carries the same date it is submitted.

8.2 Show freight, expedite and hazmat charges from the price sheet. Unit price is per purchase unit (box, case, bag), not per piece.

8.3 Approver by PR total including charges: up to \$5,000, Laser Maintenance Supervisor. \$5,000.01 to \$15,000, Maintenance Manager. Above \$15,000, Director of Plant Operations (F. Garcia). Type the approver's name. Leave signatures and signature dates blank.

##### 9. Need-by dates and expediting

9.1 Need-by is the PO date plus the standard lead time, unless the line is expedited.

9.2 Check every RD item date by date: stock in the crib, plus PO balances by promise date, plus this order at standard lead time. Expedite only when a lamp change or PM would otherwise have no parts, and only the quantity that change or PM needs. The rest goes standard, as a separate line.

9.3 Need-by on an expedited line is the Friday before the change or PM.

## PUR-07\_purchase\_requisition\_form.xlsx

[Open the file](inputs/PUR-07_purchase_requisition_form.xlsx) · Excel workbook, 7 KB

**Sheet: PR form**

| Millbrandt Turbine Components  -  PURCHASE REQUISITION |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Form PUR-07 rev C.  One form per vendor.  Copy this tab for each PR and name the tab with the PR number. |   |   |   |   |   |   |   |   |   |   |
| PR no. |   |   |   |   |   |   | Vendor |   |   |   |
| PR date |   |   |   |   |   |   | Vendor contact |   |   |   |
| Requested by |   |   |   |   |   |   | Price sheet / quote ref. |   |   |   |
| Department |   | 2140 Laser Maintenance |   |   |   |   | Buyer | Patricia Espinoza |   |   |
| Ship to |   | Receiving Dock 3, 11200 Enterprise Row, Cincinnati, OH 45241 |   |   |   |   | Order date (PO release) |   |   |   |
| Line | Crib item | Vendor P/N | Description | Purch. unit | Qty | Unit price (\$) | Extended (\$) | Acct | Need by | Ship method / notes |
| 1 |   |   |   |   |   |   |   |   |   |   |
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
|   |   |   |   | Line total |   |   | 0 |   |   |   |
| Tax exempt: Ohio manufacturing use. |   |   |   | Freight |   |   |   |   |   |   |
|   |   |   |   | Expedite charges |   |   |   |   |   |   |
|   |   |   |   | Hazmat / other charges |   |   |   |   |   |   |
|   |   |   |   | PR TOTAL |   |   | 0 |   |   |   |
| Approval |   | Name |   | Signature |   |   | Date |   |   |   |
| Requester |   |   |   |   |   |   |   |   |   |   |
| Approver (per LM-WI-022, 8.3) |   |   |   |   |   |   |   |   |   |   |
| Purchasing |   |   |   |   |   |   |   |   |   |   |

## crib\_count\_sheet\_2026-10-16.pdf

[Open the file](inputs/crib_count_sheet_2026-10-16.pdf) · PDF, 8 KB

```
--- page 1 of 2 ---
LM-F-07 rev B
Page 1
Millbrandt Turbine Components - Laser Crib Count Sheet
Form LM-F-07 rev B    Count date: Fri 10/16/2026    Counted by: R. Munoz    Start/finish: 1:10 pm / 2:55 pm
Count everything in the bin, good or bad. Put condition and expiry dates in Notes. bx = full box, bg = full bag, "+ n" = loose pieces. Crib locked during
count.
Bin
Item
Description
UoM
Pack
of
Count
Notes
A-01
41-1010
Flashlamp, Kr, 7 x 9 x 130 arc, LP-250
EA
-
6
1 has cracked envelope at cathode
end. Tagged, not usable.
A-02
41-1020
Flashlamp, Kr, 8 x 10 x 165 arc, LP-400
EA
-
4
2 new in sealed tubes. Other 2 are
used pulls from LD-03, 14-Sep tag,
clouded. Never scrapped out.
A-03
41-1030
Lamp seal kit, LP-250
EA
-
2
A-04
41-1040
Lamp seal kit, LP-400
EA
-
5
A-05
41-1050
Flow tube set, Ce-doped quartz, LP-250 (set of 2)
SET
-
1
A-06
41-1060
Flow tube set, Ce-doped quartz, LP-400 (set of 2)
SET
-
1
Checked, both tubes good.
A-08
41-1110
DI cartridge, mixed bed, 10 in
EA
2
5
1 has seal bag split, resin dried out.
Not usable.
A-09
41-1140
Air filter, power supply cabinet, LP series
EA
4
12
A-11
41-1160
Flow switch, lamp coolant loop
EA
-
1
A-12
41-1170
Simmer supply board, LP series
EA
-
1
ESD bag sealed.
B-01
41-1120
Particulate filter, 5 micron, 10 in
EA
6
6
B-03
41-1190
Chiller inhibitor/biocide, 1 L, fiber and CO2 loops
BTL
-
2
1 exp 10/31/2026, 1 exp 05/2027
B-05
44-4030
Lens tissue, 4 x 6 in, book of 50
BK
10
9
B-06
44-4040
Swab, polyester, cleanroom, bag of 100
BG
-
11
B-07
44-4050
Alignment burn paper, 1064, 20 sheets
PK
-
3
B-08
44-4060
Gloves, nitrile, powder-free, L, box of 100
BX
-
4
B-09
44-4070
ZnSe lens polish, 0.3 micron alumina, 120 mL
BTL
-
2
1 exp 10/31/2026, 1 exp 03/2028
B-10
44-4080
Conductivity standard, 10 uS/cm, 250 mL
BTL
-
2
Both exp 06/2027
B-11
44-4100
IR viewing card, 800-1700 nm
EA
-
1
B-12
44-4110
Laser eyewear, OD 7+ at 900-1100 nm
PR
-
4
No scratches, OD markings legible.
F-01
42-2010
Cover slide, BK7, 2.00 dia x 0.063 thk, AR/AR 1064
EA
25
2 bx + 14
3 of the loose ones scratched,
scrapped.
F-02
42-2020
Cover glass, fused silica, 50 dia x 2 thk, AR/AR
1030-1090
EA
10
3 bx + 7
F-03
42-2030
Cover glass, fused silica, 30 dia x 5 thk, AR/AR
1030-1090
EA
5
4 bx + 2
Counted twice.
F-04
42-2110
Focus lens, fused silica PO/CX, 50 dia, FL 200, AR
1064
EA
-
2
1 chipped at edge, into the clear
aperture. Not usable.
F-05
42-2115
Focus lens, fused silica PO/CX, 50 dia, FL 150, AR
1064
EA
-
2
F-07
42-2120
Focus doublet, fused silica, 50 dia, FL 200, AR
1030-1090
EA
-
1
F-08
42-2210
ZnSe lens, PO/CX, 1.5 in dia, 5.0 in FL, 0.300 in ET,
std AR 10.6 (abs <=0.20%)
EA
-
2
A third box in this bin was a 7.5 FL.
Moved to F-09 and counted there.
F-09
42-2220
ZnSe lens, meniscus, 2.0 in dia, 7.5 in FL, 0.380 in
ET, std AR 10.6 (abs <=0.20%)
EA
-
2
Includes the one found in F-08.
F-10
42-2310
Turning mirror, 45 deg HR 1064, FS, 1.0 in dia x 0.25
thk
EA
-
3
F-11
42-2320
Turning mirror, silicon, enh. silver, 45 deg 10.6, 2.0 in
dia x 0.400 in thk
EA
-
1

--- page 2 of 2 ---
LM-F-07 rev B
Page 2
Bin
Item
Description
UoM
Pack
of
Count
Notes
F-12
42-2410
Output coupler, LP-250, 1064
EA
-
1
F-13
42-2510
Protective window, f-theta, 105 dia x 3 thk, AR 1064
EA
-
2
N-01
43-3010
Nozzle, drill, copper, 1.5 mm
EA
10
3 bg + 4
N-02
43-3015
Nozzle, drill, copper, 1.0 mm
EA
10
1 bg + 8
N-03
43-3020
Nozzle, CO2 cut, 1.5 mm
EA
10
10 loose
N-04
43-3030
Nozzle, CO2 cut, 2.0 mm
EA
10
1 bg + 7
N-05
43-3040
Ceramic nozzle holder, CO2 head
EA
-
5
2 of the 5 cracked, scrapped.
N-06
43-3050
Coax shield nozzle, weld head
EA
-
7
N-07
43-3060
Crossjet insert
EA
-
1
N-08
43-3070
Lens seal ring, PTFE, 2.0 in
EA
10
13
N-09
43-3080
Purge filter, beam path, CO2
EA
-
3
N-10
43-3090
Height sensor cable, LC-01 head
EA
-
0
FC-1
44-4010
Acetone, spectro grade, 500 mL
BTL
-
5
3 exp 08/2027. 2 exp 10/31/2026.
FC-1
44-4020
Methanol, spectro grade, 500 mL
BTL
-
6
All exp 06/2027
Movements log is up to date through end of 1st shift today. Nothing taken since. RM
```

## laser\_crib\_stock\_record\_2026-10.xlsx

[Open the file](inputs/laser_crib_stock_record_2026-10.xlsx) · Excel workbook, 24 KB

**Sheet: Stock Oct 2026**

| Millbrandt Turbine Components - Laser Maintenance - Laser crib stock record |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Review month: October 2026.  Columns A-T carry forward from the 18-Sep review.  Columns U-AG are filled in at this review (LM-WI-022). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CARRIED FORWARD |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Description | Used on | Class | UoM | Vendor | Vendor P/N | Purch. pack | Min | Max | Spare hold | Std cost (\$/UoM) | Acct | Bin | Dated stock | Last count |
| 41-1010 | Flashlamp, Kr, 7 x 9 x 130 arc, LP-250 | LD-01, LD-02 | RD | EA | Halden Laser Service | HL-FL-250-7130 | 1 |   |   | 2 | 186 | 6410 | A-01 |   | 2026-09-18 |
| 41-1020 | Flashlamp, Kr, 8 x 10 x 165 arc, LP-400 | LD-03, LD-04 | RD | EA | Halden Laser Service | HL-FL-400-8165 | 1 |   |   | 2 | 238 | 6410 | A-02 |   | 2026-09-18 |
| 41-1030 | Lamp seal kit, LP-250 | LD-01, LD-02 | RD | EA | Halden Laser Service | HL-SK-250 | 1 |   |   | 1 | 44 | 6410 | A-03 |   | 2026-09-18 |
| 41-1040 | Lamp seal kit, LP-400 | LD-03, LD-04 | RD | EA | Halden Laser Service | HL-SK-400 | 1 |   |   | 1 | 52 | 6410 | A-04 |   | 2026-09-18 |
| 41-1050 | Flow tube set, Ce-doped quartz, LP-250 (set of 2) | LD-01, LD-02 | RD | SET | Halden Laser Service | HL-FT-250-CE | 1 |   |   | 1 | 265 | 6420 | A-05 |   | 2026-09-18 |
| 41-1060 | Flow tube set, Ce-doped quartz, LP-400 (set of 2) | LD-03, LD-04 | RD | SET | Halden Laser Service | HL-FT-400-CE | 1 |   |   | 1 | 318 | 6420 | A-06 |   | 2026-09-18 |
| 41-1110 | DI cartridge, mixed bed, 10 in | LD-01 to LD-04 | RD | EA | Halden Laser Service | HL-DI-10MB | 2 |   |   | 1 | 71 | 6410 | A-08 |   | 2026-09-18 |
| 41-1120 | Particulate filter, 5 micron, 10 in | All chillers (LD, LW, LC) | RD | EA | Brennet Scientific | BR-PF10-5 | 6 |   |   | 2 | 8.5 | 6410 | B-01 |   | 2026-09-18 |
| 41-1140 | Air filter, power supply cabinet, LP series | LD-01 to LD-04 | RD | EA | Halden Laser Service | HL-AF-0912 | 4 |   |   | 2 | 9.5 | 6410 | A-09 |   | 2026-09-18 |
| 41-1160 | Flow switch, lamp coolant loop | LD-01 to LD-04 | MM | EA | Halden Laser Service | HL-FS-03 | 1 | 1 | 2 |   | 168 | 6420 | A-11 |   | 2026-09-18 |
| 41-1170 | Simmer supply board, LP series | LD-01 to LD-04 | MM | EA | Halden Laser Service | HL-PCB-SIM2 | 1 | 0 | 1 |   | 1140 | 6420 | A-12 |   | 2026-09-18 |
| 41-1190 | Chiller inhibitor/biocide, 1 L, fiber and CO2 loops | LD-05, LD-06, LW, LC | RD | BTL | Brennet Scientific | BR-CHI-1L | 1 |   |   | 1 | 36.5 | 6410 | B-03 | Y | 2026-09-18 |
| 42-2010 | Cover slide, BK7, 2.00 dia x 0.063 thk, AR/AR 1064 | LD-01 to LD-04 | MM | EA | Ohio Valley Optics | CS-BK-2000-063-Y | 25 | 75 | 225 |   | 9.52 | 6410 | F-01 |   | 2026-09-18 |
| 42-2020 | Cover glass, fused silica, 50 dia x 2 thk, AR/AR 1030-1090 | LD-05, LD-06 | MM | EA | Ohio Valley Optics | CG-FS-50-2-F | 10 | 40 | 100 |   | 22.4 | 6410 | F-02 |   | 2026-09-18 |
| 42-2030 | Cover glass, fused silica, 30 dia x 5 thk, AR/AR 1030-1090 | LW-01, LW-02 | MM | EA | Ohio Valley Optics | CG-FS-30-5-F | 5 | 15 | 40 |   | 38.4 | 6410 | F-03 |   | 2026-09-18 |
| 42-2110 | Focus lens, fused silica PO/CX, 50 dia, FL 200, AR 1064 | LD-01, LD-02 | MM | EA | Ohio Valley Optics | FL-FS-50-200-Y | 1 | 1 | 3 |   | 265 | 6420 | F-04 |   | 2026-09-18 |
| 42-2115 | Focus lens, fused silica PO/CX, 50 dia, FL 150, AR 1064 | LD-03, LD-04 | MM | EA | Ohio Valley Optics | FL-FS-50-150-Y | 1 | 1 | 3 |   | 265 | 6420 | F-05 |   | 2026-09-18 |
| 42-2120 | Focus doublet, fused silica, 50 dia, FL 200, AR 1030-1090 | LD-05, LD-06 | MM | EA | Ohio Valley Optics | FD-FS-50-200-F | 1 | 1 | 2 |   | 610 | 6420 | F-07 |   | 2026-09-18 |
| 42-2210 | ZnSe lens, PO/CX, 1.5 in dia, 5.0 in FL, 0.300 in ET, std AR 10.6 (abs &lt;=0.20%) | LC-02 | MM | EA | Kessling IR Optics | KZ-150500-P30 | 1 | 2 | 4 |   | 312 | 6420 | F-08 |   | 2026-09-18 |
| 42-2220 | ZnSe lens, meniscus, 2.0 in dia, 7.5 in FL, 0.380 in ET, std AR 10.6 (abs &lt;=0.20%) | LC-01 | MM | EA | Kessling IR Optics | KZ-200750-M38 | 1 | 2 | 5 |   | 458 | 6420 | F-09 |   | 2026-09-18 |
| 42-2310 | Turning mirror, 45 deg HR 1064, FS, 1.0 in dia x 0.25 thk | LD-01 to LD-04 | MM | EA | Ohio Valley Optics | TM-FS-25-45-Y | 1 | 2 | 4 |   | 148 | 6420 | F-10 |   | 2026-09-18 |
| 42-2320 | Turning mirror, silicon, enh. silver, 45 deg 10.6, 2.0 in dia x 0.400 in thk | LC-01, LC-02 | MM | EA | Kessling IR Optics | KM-SI-200400-ES | 1 | 1 | 3 |   | 229 | 6420 | F-11 |   | 2026-09-18 |
| 42-2410 | Output coupler, LP-250, 1064 | LD-01, LD-02 | MM | EA | Ohio Valley Optics | OC-LP250-Y | 1 | 0 | 1 |   | 420 | 6420 | F-12 |   | 2026-09-18 |
| 42-2510 | Protective window, f-theta, 105 dia x 3 thk, AR 1064 | LE-01 | MM | EA | Ohio Valley Optics | PW-105-3-Y | 1 | 1 | 3 |   | 64 | 6410 | F-13 |   | 2026-09-18 |
| 43-3010 | Nozzle, drill, copper, 1.5 mm | LD-01 to LD-04 | MM | EA | Carrick Cutting &amp; Welding Supply | CN-D15 | 10 | 40 | 120 |   | 4.6 | 6410 | N-01 |   | 2026-09-18 |
| 43-3015 | Nozzle, drill, copper, 1.0 mm | LD-05, LD-06 | MM | EA | Carrick Cutting &amp; Welding Supply | CN-D10 | 10 | 20 | 60 |   | 4.9 | 6410 | N-02 |   | 2026-09-18 |
| 43-3020 | Nozzle, CO2 cut, 1.5 mm | LC-01, LC-02 | MM | EA | Carrick Cutting &amp; Welding Supply | CN-C15 | 10 | 10 | 30 |   | 5.8 | 6410 | N-03 |   | 2026-09-18 |
| 43-3030 | Nozzle, CO2 cut, 2.0 mm | LC-01 | MM | EA | Carrick Cutting &amp; Welding Supply | CN-C20 | 10 | 10 | 30 |   | 5.8 | 6410 | N-04 |   | 2026-09-18 |
| 43-3040 | Ceramic nozzle holder, CO2 head | LC-01, LC-02 | MM | EA | Carrick Cutting &amp; Welding Supply | CH-CER-28 | 1 | 3 | 8 |   | 42 | 6410 | N-05 |   | 2026-09-18 |
| 43-3050 | Coax shield nozzle, weld head | LW-01, LW-02 | MM | EA | Carrick Cutting &amp; Welding Supply | WN-CX-08 | 1 | 4 | 12 |   | 27.5 | 6410 | N-06 |   | 2026-09-18 |
| 43-3060 | Crossjet insert | LD-05, LD-06, LW | MM | EA | Carrick Cutting &amp; Welding Supply | XJ-INS-2 | 1 | 1 | 3 |   | 88 | 6420 | N-07 |   | 2026-09-18 |
| 43-3070 | Lens seal ring, PTFE, 2.0 in | LC-01 | MM | EA | Carrick Cutting &amp; Welding Supply | LS-PT-200 | 10 | 5 | 20 |   | 3.2 | 6410 | N-08 |   | 2026-09-18 |
| 43-3080 | Purge filter, beam path, CO2 | LC-01, LC-02 | RD | EA | Carrick Cutting &amp; Welding Supply | PF-BP-01 | 1 |   |   | 1 | 61 | 6410 | N-09 |   | 2026-09-18 |
| 43-3090 | Height sensor cable, LC-01 head | LC-01 | MM | EA | Carrick Cutting &amp; Welding Supply | HS-CBL-3M | 1 | 0 | 1 |   | 212 | 6420 | N-10 |   | 2026-09-18 |
| 44-4010 | Acetone, spectro grade, 500 mL | All optics | MM | BTL | Brennet Scientific | BR-AC-S500 | 1 | 4 | 12 |   | 31.4 | 6410 | FC-1 | Y | 2026-09-18 |
| 44-4020 | Methanol, spectro grade, 500 mL | All optics | MM | BTL | Brennet Scientific | BR-ME-S500 | 1 | 4 | 10 |   | 29.8 | 6410 | FC-1 | Y | 2026-09-18 |
| 44-4030 | Lens tissue, 4 x 6 in, book of 50 | All optics | MM | BK | Brennet Scientific | BR-LT-46 | 10 | 10 | 30 |   | 7.8 | 6410 | B-05 |   | 2026-09-18 |
| 44-4040 | Swab, polyester, cleanroom, bag of 100 | All optics | MM | BG | Brennet Scientific | BR-SW-PE100 | 1 | 6 | 15 |   | 24.6 | 6410 | B-06 |   | 2026-09-18 |
| 44-4050 | Alignment burn paper, 1064, 20 sheets | LD, LW | MM | PK | Brennet Scientific | BR-BP-20 | 1 | 3 | 8 |   | 41 | 6410 | B-07 |   | 2026-09-18 |
| 44-4060 | Gloves, nitrile, powder-free, L, box of 100 | All | MM | BX | Brennet Scientific | BR-GN-L100 | 1 | 6 | 20 |   | 17.9 | 6410 | B-08 |   | 2026-09-18 |
| 44-4070 | ZnSe lens polish, 0.3 micron alumina, 120 mL | LC-01, LC-02 | MM | BTL | Brennet Scientific | BR-PO-03 | 1 | 1 | 3 |   | 33 | 6410 | B-09 | Y | 2026-09-18 |
| 44-4080 | Conductivity standard, 10 uS/cm, 250 mL | DI loops | MM | BTL | Brennet Scientific | BR-CS-10 | 1 | 1 | 3 |   | 39 | 6410 | B-10 | Y | 2026-09-18 |
| 44-4100 | IR viewing card, 800-1700 nm | LD, LW, LE-01 | MM | EA | Brennet Scientific | BR-IRC-0817 | 1 | 1 | 3 |   | 72 | 6410 | B-11 |   | 2026-09-18 |
| 44-4110 | Laser eyewear, OD 7+ at 900-1100 nm | LD, LW, LE-01 | MM | PR | Brennet Scientific | BR-EW-7YF | 1 | 2 | 6 |   | 189 | 6420 | B-12 |   | 2026-09-18 |

… (more columns in the original file)

**Sheet: Movements**

| Date | Item | Description | Type | Qty (UoM) | Cell / area | PO | By | Note |
|---|---|---|---|---|---|---|---|---|
| 2026-09-21 | 41-1010 | Flashlamp, Kr, 7 x 9 x 130 arc, LP-250 | ISS | 2 | LD-01 |   | TS | Lamp change |
| 2026-09-21 | 41-1030 | Lamp seal kit, LP-250 | ISS | 1 | LD-01 |   | TS | Lamp change |
| 2026-09-21 | 42-2010 | Cover slide, BK7, 2.00 dia x 0.063 thk, AR/AR 1064 | ISS | 10 | LD-01 |   | RM |   |
| 2026-09-21 | 42-2010 | Cover slide, BK7, 2.00 dia x 0.063 thk, AR/AR 1064 | ISS | 10 | LD-02 |   | JW |   |
| 2026-09-21 | 43-3010 | Nozzle, drill, copper, 1.5 mm | ISS | 5 | LD-01 |   | JW |   |
| 2026-09-21 | 43-3030 | Nozzle, CO2 cut, 2.0 mm | ISS | 3 | LC-01 |   | RM |   |
| 2026-09-21 | 43-3040 | Ceramic nozzle holder, CO2 head | ISS | 1 | LC-02 |   | TS |   |
| 2026-09-21 | 43-3050 | Coax shield nozzle, weld head | ISS | 1 | LW-01 |   | JW |   |
| 2026-09-21 | 43-3070 | Lens seal ring, PTFE, 2.0 in | ISS | 1 | LC-01 |   | TS |   |
| 2026-09-21 | 44-4060 | Gloves, nitrile, powder-free, L, box of 100 | ISS | 1 | LD bench |   | TS |   |
| 2026-09-22 | 42-2010 | Cover slide, BK7, 2.00 dia x 0.063 thk, AR/AR 1064 | ISS | 10 | LD-03 |   | JW |   |
| 2026-09-22 | 42-2010 | Cover slide, BK7, 2.00 dia x 0.063 thk, AR/AR 1064 | ISS | 11 | LD-04 |   | TS |   |
| 2026-09-22 | 42-2010 | Cover slide, BK7, 2.00 dia x 0.063 thk, AR/AR 1064 | ISS | 10 | LD-01 |   | TS |   |
| 2026-09-22 | 42-2020 | Cover glass, fused silica, 50 dia x 2 thk, AR/AR 1030-1090 | ISS | 6 | LD-05 |   | RM |   |
| 2026-09-22 | 42-2020 | Cover glass, fused silica, 50 dia x 2 thk, AR/AR 1030-1090 | ISS | 8 | LD-06 |   | TS |   |
| 2026-09-22 | 43-3020 | Nozzle, CO2 cut, 1.5 mm | ISS | 3 | LC-01 |   | TS |   |
| 2026-09-22 | 44-4020 | Methanol, spectro grade, 500 mL | ISS | 1 | LD bench |   | TS |   |
| 2026-09-22 | 44-4030 | Lens tissue, 4 x 6 in, book of 50 | ISS | 2 | LD bench |   | TS |   |
| 2026-09-22 | 44-4040 | Swab, polyester, cleanroom, bag of 100 | ISS | 1 | LD bench |   | TS |   |
| 2026-09-22 | 44-4060 | Gloves, nitrile, powder-free, L, box of 100 | ISS | 1 | LC-01 |   | TS |   |
| 2026-09-23 | 42-2010 | Cover slide, BK7, 2.00 dia x 0.063 thk, AR/AR 1064 | ISS | 10 | LD-02 |   | RM |   |
| 2026-09-23 | 42-2220 | ZnSe lens, meniscus, 2.0 in dia, 7.5 in FL, 0.380 in ET, std AR 10.6 (abs &lt;=0.20%) | ISS | 1 | LC-01 |   | TS | Thermal lensing, burn spot |
| 2026-09-23 | 44-4030 | Lens tissue, 4 x 6 in, book of 50 | ISS | 2 | LC-01 |   | JW |   |
| 2026-09-24 | 42-2010 | Cover slide, BK7, 2.00 dia x 0.063 thk, AR/AR 1064 | ISS | 11 | LD-03 |   | RM |   |
| 2026-09-24 | 43-3010 | Nozzle, drill, copper, 1.5 mm | ISS | 6 | LD-02 |   | RM |   |
| 2026-09-24 | 43-3020 | Nozzle, CO2 cut, 1.5 mm | ISS | 2 | LC-02 |   | TS |   |
| 2026-09-24 | 43-3030 | Nozzle, CO2 cut, 2.0 mm | ISS | 3 | LC-01 |   | RM |   |
| 2026-09-24 | 44-4050 | Alignment burn paper, 1064, 20 sheets | ISS | 1 | LD-02 |   | RM |   |
| 2026-09-25 | 41-1010 | Flashlamp, Kr, 7 x 9 x 130 arc, LP-250 | REC | 6 |   | P-318102 | RM |   |
| 2026-09-25 | 42-2020 | Cover glass, fused silica, 50 dia x 2 thk, AR/AR 1030-1090 | ISS | 7 | LD-05 |   | TS |   |
| 2026-09-25 | 42-2030 | Cover glass, fused silica, 30 dia x 5 thk, AR/AR 1030-1090 | ISS | 2 | LW-01 |   | RM |   |
| 2026-09-25 | 42-2030 | Cover glass, fused silica, 30 dia x 5 thk, AR/AR 1030-1090 | ISS | 2 | LW-02 |   | JW |   |
| 2026-09-25 | 42-2030 | Cover glass, fused silica, 30 dia x 5 thk, AR/AR 1030-1090 | ISS | 2 | LW-01 |   | JW |   |
| 2026-09-25 | 43-3020 | Nozzle, CO2 cut, 1.5 mm | ISS | 4 | LC-01 |   | JW |   |
| 2026-09-28 | 43-3015 | Nozzle, drill, copper, 1.0 mm | ISS | 6 | LD-05 |   | JW |   |
| 2026-09-28 | 44-4020 | Methanol, spectro grade, 500 mL | ISS | 1 | LC-02 |   | RM |   |
| 2026-09-29 | 44-4100 | IR viewing card, 800-1700 nm | ISS | 1 | LW-02 |   | RM |   |
| 2026-09-30 | 44-4020 | Methanol, spectro grade, 500 mL | REC | 7 |   | P-318659 | RM |   |
| 2026-09-30 | 44-4040 | Swab, polyester, cleanroom, bag of 100 | REC | 10 |   | P-318659 | RM |   |
| 2026-09-30 | 42-2020 | Cover glass, fused silica, 50 dia x 2 thk, AR/AR 1030-1090 | ISS | 7 | LD-06 |   | JW |   |
| 2026-09-30 | 44-4020 | Methanol, spectro grade, 500 mL | ISS | 1 | LD bench |   | JW |   |
| 2026-09-30 | 44-4030 | Lens tissue, 4 x 6 in, book of 50 | ISS | 2 | LW-01 |   | TS |   |
| 2026-09-30 | 44-4040 | Swab, polyester, cleanroom, bag of 100 | ISS | 1 | LW-01 |   | TS |   |
| 2026-10-01 | 42-2010 | Cover slide, BK7, 2.00 dia x 0.063 thk, AR/AR 1064 | REC | 175 |   | P-318657 | RM |   |
| 2026-10-01 | 42-2020 | Cover glass, fused silica, 50 dia x 2 thk, AR/AR 1030-1090 | REC | 80 |   | P-318657 | RM |   |
| 2026-10-02 | 43-3010 | Nozzle, drill, copper, 1.5 mm | REC | 50 |   | P-318658 | RM |   |
| 2026-10-02 | 43-3030 | Nozzle, CO2 cut, 2.0 mm | REC | 30 |   | P-318658 | RM |   |
| 2026-10-02 | 42-2010 | Cover slide, BK7, 2.00 dia x 0.063 thk, AR/AR 1064 | ISS | 10 | LD-02 |   | TS |   |
| 2026-10-02 | 42-2020 | Cover glass, fused silica, 50 dia x 2 thk, AR/AR 1030-1090 | ISS | 7 | LD-05 |   | TS |   |
| 2026-10-02 | 42-2030 | Cover glass, fused silica, 30 dia x 5 thk, AR/AR 1030-1090 | ISS | 2 | LW-02 |   | JW |   |
| 2026-10-02 | 43-3020 | Nozzle, CO2 cut, 1.5 mm | ISS | 3 | LC-02 |   | TS |   |
| 2026-10-02 | 44-4010 | Acetone, spectro grade, 500 mL | ISS | 1 | LD bench |   | JW |   |
| 2026-10-05 | 41-1010 | Flashlamp, Kr, 7 x 9 x 130 arc, LP-250 | ISS | 2 | LD-02 |   | RM | Lamp change |
| 2026-10-05 | 41-1030 | Lamp seal kit, LP-250 | ISS | 1 | LD-02 |   | RM | Lamp change |
| 2026-10-05 | 42-2010 | Cover slide, BK7, 2.00 dia x 0.063 thk, AR/AR 1064 | ISS | 9 | LD-02 |   | RM |   |
| 2026-10-05 | 42-2010 | Cover slide, BK7, 2.00 dia x 0.063 thk, AR/AR 1064 | ISS | 10 | LD-04 |   | JW |   |
| 2026-10-05 | 42-2020 | Cover glass, fused silica, 50 dia x 2 thk, AR/AR 1030-1090 | ISS | 6 | LD-06 |   | JW |   |
| 2026-10-05 | 43-3010 | Nozzle, drill, copper, 1.5 mm | ISS | 7 | LD-03 |   | RM |   |
| 2026-10-06 | 42-2010 | Cover slide, BK7, 2.00 dia x 0.063 thk, AR/AR 1064 | ISS | 10 | LD-01 |   | RM |   |

… (42 more rows in the original file)

**Sheet: PR log**

| PR no. | Date | Vendor | Raised by | Total incl. freight &amp; charges (\$) | PO no. | Status |
|---|---|---|---|---|---|---|
| LM-26-044 | 2026-07-29 | Brennet Scientific | TS | 412.35 | P-318101 | Closed |
| LM-26-045 | 2026-07-29 | Halden Laser Service | TS | 2116 | P-318102 | Open, 41-1020 balance |
| LM-26-046 | 2026-07-29 | Ohio Valley Optics | TS | 2862 | P-318103 | Closed |
| LM-26-047 | 2026-07-29 | Carrick Cutting &amp; Welding Supply | TS | 334.5 | P-318104 | Closed |
| LM-26-048 | 2026-08-26 | Halden Laser Service | TS | 474 | P-318377 | Closed |
| LM-26-049 | 2026-08-26 | Kessling IR Optics | TS | 1396 | P-318378 | Closed |
| LM-26-050 | 2026-08-26 | Ohio Valley Optics | RM | 3206 | P-318379 | Closed |
| LM-26-051 | 2026-08-26 | Carrick Cutting &amp; Welding Supply | RM | 618.5 | P-318380 | Closed |
| LM-26-052 | 2026-08-26 | Brennet Scientific | RM | 587.1 | P-318381 | Closed |
| LM-26-053 | 2026-09-23 | Halden Laser Service | TS | 313 | P-318655 | Open |
| LM-26-054 | 2026-09-23 | Kessling IR Optics | TS | 1104 | P-318656 | Cancelled 10/9 |
| LM-26-055 | 2026-09-23 | Ohio Valley Optics | TS | 3606 | P-318657 | Open, 42-2120 |
| LM-26-056 | 2026-09-23 | Carrick Cutting &amp; Welding Supply | TS | 606.5 | P-318658 | Open, 43-3010 balance |
| LM-26-057 | 2026-09-23 | Brennet Scientific | TS | 739.7 | P-318659 | Open, 44-4060 |

## laser\_run\_plan\_and\_PM\_Oct26-Jan27.xlsx

[Open the file](inputs/laser_run_plan_and_PM_Oct26-Jan27.xlsx) · Excel workbook, 11 KB

**Sheet: Cells and counters**

| Laser cells - lamp counters and service limits |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Counters read 16-Oct-2026, at end of production for the week. Week of 19-Oct starts from these readings. |   |   |   |   |   |   |   |   |   |   |
| Cell | Machine | Process | Laser | Wavelength | Avg rep rate (Hz) | Lamp (crib item) | Lamps per change | Lamp service limit (shots) | Counter 16-Oct (shots since change) | Last lamp change |
| LD-01 | Halden LP-250 | Percussion drill | Nd:YAG, lamp-pumped, pulsed | 1064 nm | 8 | 41-1010 | 2 | 8000000 | 3712400 | 2026-09-21 |
| LD-02 | Halden LP-250 | Percussion drill | Nd:YAG, lamp-pumped, pulsed | 1064 nm | 10 | 41-1010 | 2 | 8000000 | 2021800 | 2026-10-05 |
| LD-03 | Halden LP-400 | Trepan drill | Nd:YAG, lamp-pumped, pulsed | 1064 nm | 5 | 41-1020 | 2 | 6000000 | 3548900 | 2026-09-14 |
| LD-04 | Halden LP-400 | Trepan drill | Nd:YAG, lamp-pumped, pulsed | 1064 nm | 6 | 41-1020 | 2 | 6000000 | 5051700 | 2026-08-31 |
| LD-05 | Orrin QX-150 | Percussion drill | QCW fiber | 1070 nm | n/a | n/a | n/a | n/a | n/a | n/a |
| LD-06 | Orrin QX-150 | Percussion drill | QCW fiber | 1070 nm | n/a | n/a | n/a | n/a | n/a | n/a |
| LW-01 | Orrin CW-3000 | Weld | CW fiber | 1070 nm | n/a | n/a | n/a | n/a | n/a | n/a |
| LW-02 | Orrin CW-3000 | Weld | CW fiber | 1070 nm | n/a | n/a | n/a | n/a | n/a | n/a |
| LC-01 | Tessmer TL-4000 | Flat sheet cut | CO2 | 10.6 um | n/a | n/a | n/a | n/a | n/a | n/a |
| LC-02 | Tessmer TL-2500 | 5-axis trim | CO2 | 10.6 um | n/a | n/a | n/a | n/a | n/a | n/a |
| LE-01 | Orrin MK-20 | Part marking | Pulsed fiber | 1064 nm | n/a | n/a | n/a | n/a | n/a | n/a |

**Sheet: Run plan**

| Planned beam-on hours per week, by cell |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Production Planning, S. Jimenez. Issued 15-Oct-2026. Week commencing Monday. |   |   |   |   |   |   |   |   |   |   |   |   |
| Cell | 2026-10-19 | 2026-10-26 | 2026-11-02 | 2026-11-09 | 2026-11-16 | 2026-11-23 | 2026-11-30 | 2026-12-07 | 2026-12-14 | 2026-12-21 | 2026-12-28 | 2027-01-04 |
| LD-01 | 32 | 32 | 32 | 32 | 32 | 20 | 32 | 32 | 32 | 19 | 0 | 24 |
| LD-02 | 28 | 28 | 28 | 0 | 0 | 17 | 28 | 28 | 28 | 17 | 0 | 21 |
| LD-03 | 40 | 40 | 40 | 40 | 40 | 24 | 40 | 40 | 40 | 24 | 0 | 30 |
| LD-04 | 36 | 36 | 36 | 36 | 36 | 22 | 36 | 36 | 36 | 22 | 0 | 27 |
| LD-05 | 44 | 44 | 44 | 44 | 44 | 26 | 44 | 44 | 44 | 26 | 0 | 33 |
| LD-06 | 44 | 44 | 44 | 44 | 44 | 26 | 44 | 44 | 44 | 26 | 0 | 33 |
| LW-01 | 30 | 30 | 30 | 30 | 30 | 18 | 30 | 30 | 30 | 18 | 0 | 22 |
| LW-02 | 26 | 26 | 26 | 30 | 30 | 18 | 30 | 30 | 30 | 18 | 0 | 22 |
| LC-01 | 38 | 38 | 38 | 38 | 38 | 22 | 38 | 38 | 38 | 22 | 0 | 28 |
| LC-02 | 34 | 34 | 34 | 34 | 34 | 20 | 34 | 34 | 34 | 20 | 0 | 25 |
| LE-01 | 12 | 12 | 12 | 12 | 12 | 8 | 12 | 12 | 12 | 8 | 0 | 9 |
| LD-02: down weeks of 9-Nov and 16-Nov, Z-axis ball screw replacement. |   |   |   |   |   |   |   |   |   |   |   |   |
| Week of 23-Nov: Thanksgiving, 3 days. Week of 21-Dec: 3 days. Plant closed 24-Dec to 3-Jan. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: PM schedule**

| Laser PM schedule, 19-Oct-2026 to 15-Jan-2027 |   |   |   |
|---|---|---|---|
| M = monthly, Q = quarterly, S = semi-annual (includes everything in the Q). |   |   |   |
| Due | Cell | PM | Work order |
| 2026-10-20 | LD-03 | M | WO-77425 |
| 2026-10-21 | LD-02 | M | WO-77428 |
| 2026-10-22 | LD-05 | Q | WO-77431 |
| 2026-10-23 | LD-06 | M | WO-77434 |
| 2026-10-26 | LW-01 | M | WO-77437 |
| 2026-10-28 | LD-01 | Q | WO-77440 |
| 2026-10-29 | LC-01 | Q | WO-77443 |
| 2026-10-30 | LW-02 | M | WO-77446 |
| 2026-11-03 | LC-02 | M | WO-77449 |
| 2026-11-04 | LD-04 | M | WO-77452 |
| 2026-11-06 | LE-01 | M | WO-77455 |
| 2026-11-11 | LD-02 | S | WO-77458 |
| 2026-11-12 | LD-06 | S | WO-77461 |
| 2026-11-17 | LW-02 | M | WO-77464 |
| 2026-11-18 | LD-03 | Q | WO-77467 |
| 2026-11-19 | LD-05 | M | WO-77470 |
| 2026-11-23 | LD-01 | M | WO-77473 |
| 2026-11-24 | LW-01 | Q | WO-77476 |
| 2026-11-30 | LC-01 | M | WO-77479 |
| 2026-12-01 | LC-02 | S | WO-77482 |
| 2026-12-02 | LD-04 | S | WO-77485 |
| 2026-12-08 | LE-01 | M | WO-77488 |
| 2026-12-09 | LW-02 | S | WO-77491 |
| 2026-12-10 | LD-02 | M | WO-77494 |
| 2026-12-14 | LD-06 | M | WO-77497 |
| 2026-12-15 | LD-03 | M | WO-77500 |
| 2026-12-16 | LD-01 | M | WO-77503 |
| 2026-12-17 | LD-05 | M | WO-77506 |
| 2026-12-18 | LW-01 | M | WO-77509 |
| 2026-12-21 | LC-01 | M | WO-77512 |
| 2027-01-05 | LC-02 | M | WO-77515 |
| 2027-01-06 | LD-04 | M | WO-77518 |
| 2027-01-07 | LE-01 | M | WO-77521 |
| 2027-01-12 | LD-03 | M | WO-77524 |
| 2027-01-13 | LD-01 | M | WO-77527 |

**Sheet: PM kits**

| Crib parts used per PM, by machine group |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Full quantity for each PM. M PMs are clean and inspect only, no kit parts. Lamps are not a PM item: they change on shot count. |   |   |   |   |   |   |   |   |   |   |   |
| Machine group | Cells | PM | 41-1030 | 41-1040 | 41-1050 | 41-1060 | 41-1110 | 41-1120 | 41-1140 | 41-1190 | 43-3080 |
|   |   |   | Lamp seal kit | Lamp seal kit | Flow tube set | Flow tube set | DI cartridge | Particulate filter | Air filter | Chiller inhibitor/biocide | Purge filter |
| LP-250 | LD-01, LD-02 | Q |   |   |   |   | 1 | 1 | 2 |   |   |
| LP-250 | LD-01, LD-02 | S | 1 |   | 1 |   | 1 | 1 | 2 |   |   |
| LP-400 | LD-03, LD-04 | Q |   |   |   |   | 2 | 1 | 2 |   |   |
| LP-400 | LD-03, LD-04 | S |   | 1 |   | 1 | 2 | 1 | 2 |   |   |
| Fiber | LD-05, LD-06, LW-01, LW-02 | Q |   |   |   |   |   | 1 |   |   |   |
| Fiber | LD-05, LD-06, LW-01, LW-02 | S |   |   |   |   |   | 1 |   | 1 |   |
| CO2 | LC-01, LC-02 | Q |   |   |   |   |   | 1 |   |   | 1 |
| CO2 | LC-01, LC-02 | S |   |   |   |   |   | 1 |   | 1 | 1 |
| One lamp seal kit is also used at every lamp change (41-1030 on LP-250, 41-1040 on LP-400). |   |   |   |   |   |   |   |   |   |   |   |

## open\_POs\_dept2140\_2026-10-16.csv

[Open the file](inputs/open_POs_dept2140_2026-10-16.csv) · CSV table, 2 KB

| PO | Line | PO Date | Vendor | Crib Item | Vendor PN | Description | Purch UoM | Qty Ord | Qty Recd | Unit Price | Due Date | Promise Date | Status | Buyer Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P-318102 | 1 | 07/30/2026 | Halden Laser Service | 41-1010 | HL-FL-250-7130 | Flashlamp, Kr, 7 x 9 x 130 arc, LP-250 | EA | 6 | 6 | 186.00 | 09/10/2026 |   | CLOSED | Received late 9/25 |
| P-318102 | 2 | 07/30/2026 | Halden Laser Service | 41-1020 | HL-FL-400-8165 | Flashlamp, Kr, 8 x 10 x 165 arc, LP-400 | EA | 4 | 2 | 238.00 | 09/10/2026 | 11/20/2026 | OPEN PARTIAL | 2 rec'd 9/11. Balance back-ordered. Halden ack 10/14: ships to arrive 11/20 |
| P-318655 | 1 | 09/24/2026 | Halden Laser Service | 41-1050 | HL-FT-250-CE | Flow tube set, Ce-doped quartz, LP-250 (set of 2) | SET | 1 | 0 | 265.00 | 11/05/2026 | 11/05/2026 | OPEN | Acknowledged |
| P-318656 | 1 | 09/24/2026 | Kessling IR Optics | 42-2210 | KZ-150500-P30 | ZnSe lens, PO/CX, 1.5 in dia, 5.0 in FL, 0.300 in ET, std AR 10.6 (abs &lt;=0.20%) | EA | 2 | 0 | 312.00 | 10/15/2026 |   | CANCELLED | Kessling out of CO2 optics. Cancelled 10/9, nothing will ship |
| P-318656 | 2 | 09/24/2026 | Kessling IR Optics | 42-2320 | KM-SI-200400-ES | Turning mirror, silicon, enh. silver, 45 deg 10.6, 2.0 in dia x 0.400 in thk | EA | 2 | 0 | 229.00 | 10/15/2026 |   | CANCELLED | As line 1 |
| P-318657 | 1 | 09/24/2026 | Ohio Valley Optics | 42-2010 | CS-BK-2000-063-Y | Cover slide, BK7, 2.00 dia x 0.063 thk, AR/AR 1064 | BX25 | 7 | 7 | 212.00 | 10/01/2026 |   | CLOSED |   |
| P-318657 | 2 | 09/24/2026 | Ohio Valley Optics | 42-2020 | CG-FS-50-2-F | Cover glass, fused silica, 50 dia x 2 thk, AR/AR 1030-1090 | BX10 | 8 | 8 | 189.00 | 10/01/2026 |   | CLOSED |   |
| P-318657 | 3 | 09/24/2026 | Ohio Valley Optics | 42-2120 | FD-FS-50-200-F | Focus doublet, fused silica, 50 dia, FL 200, AR 1030-1090 | EA | 1 | 0 | 610.00 | 11/05/2026 | 11/05/2026 | OPEN | Acknowledged |
| P-318658 | 1 | 09/24/2026 | Carrick Cutting &amp; Welding Supply | 43-3010 | CN-D15 | Nozzle, drill, copper, 1.5 mm | BG10 | 9 | 5 | 46.00 | 10/01/2026 | 10/23/2026 | OPEN PARTIAL | 5 bags rec'd 10/2. Balance promised 10/23 |
| P-318658 | 2 | 09/24/2026 | Carrick Cutting &amp; Welding Supply | 43-3030 | CN-C20 | Nozzle, CO2 cut, 2.0 mm | BG10 | 3 | 3 | 58.00 | 10/01/2026 |   | CLOSED |   |
| P-318659 | 1 | 09/24/2026 | Brennet Scientific | 44-4020 | BR-ME-S500 | Methanol, spectro grade, 500 mL | BTL | 7 | 7 | 29.80 | 10/01/2026 |   | CLOSED |   |
| P-318659 | 2 | 09/24/2026 | Brennet Scientific | 44-4040 | BR-SW-PE100 | Swab, polyester, cleanroom, bag of 100 | BG | 10 | 10 | 24.60 | 10/01/2026 |   | CLOSED |   |
| P-318659 | 3 | 09/24/2026 | Brennet Scientific | 44-4060 | BR-GN-L100 | Gloves, nitrile, powder-free, L, box of 100 | BX | 14 | 0 | 17.90 | 10/01/2026 | 10/21/2026 | OPEN | Back-ordered, promised 10/21 |

## vendor\_price\_sheets\_Q4-2026.pdf

[Open the file](inputs/vendor_price_sheets_Q4-2026.pdf) · PDF, 12 KB

```
--- page 1 of 4 ---
HALDEN LASER SERVICE
Service parts for LP-series lamp-pumped Nd:YAG systems  |  Novi, MI
Price sheet HLS-26Q4-1187 for Millbrandt Turbine Components, Cincinnati, OH
Valid for orders received 1 October to 31 December 2026  |  Contact: Scott Rahman, Parts Sales,
s.rahman@haldenlaserservice.com
Part no.
Description
Sold as
Price
Lead time ARO
HL-FL-250-7130
Flashlamp, Kr, 7 x 9 x 130 arc, LP-250
Each, min 2
$186.00
6 wk
HL-FL-400-8165B
Flashlamp, Kr, 8 x 10 x 165 arc, LP-400. Replaces
HL-FL-400-8165 (discontinued). Same bore, arc, connectors, fill
and service limit. See note 1.
Each, min 2
$238.00
6 wk
HL-FL-600-9190
Flashlamp, Kr, 9 x 11 x 190 arc, LP-600
Each, min 2
$296.00
6 wk
HL-SK-250
Lamp seal kit, LP-250
Each
$44.00
2 wk
HL-SK-400
Lamp seal kit, LP-400
Each
$52.00
2 wk
HL-FT-250-CE
Flow tube set, Ce-doped quartz, LP-250 (set of 2)
Set
$265.00
6 wk
HL-FT-400-CE
Flow tube set, Ce-doped quartz, LP-400 (set of 2)
Set
$318.00
6 wk
HL-FT-400-SM
Flow tube set, Sm-doped, LP-400 (set of 2)
Set
$402.00
8 wk
HL-DI-10MB
DI cartridge, mixed bed, 10 in
Pack of 2
$142.00
2 wk
HL-AF-0912
Air filter, power supply cabinet, LP series
Pack of 4
$38.00
2 wk
HL-FS-03
Flow switch, lamp coolant loop
Each
$168.00
3 wk
HL-PCB-SIM2
Simmer supply board, LP series
Each
$1,140.00
8 wk
HL-PCB-TRG4
Trigger board, LP series
Each
$685.00
4 wk
HL-RD-250-8
Nd:YAG rod, 8 x 150, AR/AR, LP-250
Each
$3,480.00
10 wk
Notes and terms
1. Open orders for HL-FL-400-8165 will be filled with HL-FL-400-8165B at the same price. The two may be mixed in stock. Do not mix
old and new in one pump chamber.
2. Priority Release (LP-250 and LP-400 flashlamps only): up to 4 lamps per order from emergency stock. Ships 5 working days ARO,
next-day air. Add $60.00 per lamp, plus $85.00 air freight per shipment. Minimum 2 lamps.
3. All other lines ship ground as each becomes ready. Freight is a flat $48.00 per order.
4. No minimum order. Net 30. Lamp warranty is void past the service limit.

--- page 2 of 4 ---
Ohio Valley Optics
Laser optics and replacement windows   -   Dayton, Ohio
Quotation OVQ-60418, 12 October 2026, for Millbrandt Turbine Components (attn. P. Espinoza). Firm through 31 December 2026.
Inside sales: Nadia Bell, nbell@ohiovalleyoptics.com. Dimensions in mm. Tolerance on lens FL +/-1%.
1-micron optics
Part no.
Description
Sold as
Price
Lead time
CS-BK-2000-063-Y
Cover slide, BK7, 50.8 dia x 1.6 thk, AR/AR 1064
Box of 25
1-5 bx $238.00
6-11 bx $212.00
12+ bx $194.00
Stock, 1 wk
CS-BK-2000-063-N
Cover slide, BK7, 50.8 dia x 1.6 thk, uncoated
Box of 25
1-5 bx $104.00
6+ bx $92.00
Stock, 1 wk
CG-FS-50-2-F
Cover glass, fused silica, 50 dia x 2 thk, AR/AR 1030-1090
Box of 10
1-7 bx $224.00
8+ bx $189.00
Stock, 1 wk
CG-FS-50-2-Y
Cover glass, fused silica, 50 dia x 2 thk, AR/AR 1064
Box of 10
1-7 bx $218.00
8+ bx $184.00
Stock, 1 wk
CG-FS-30-5-F
Cover glass, fused silica, 30 dia x 5 thk, AR/AR 1030-1090
Box of 5
$192.00
2 wk
FL-FS-50-200-Y
Focus lens, fused silica PO/CX, 50 dia, FL 200, AR 1064
Each
$265.00
3 wk
FL-FS-50-150-Y
Focus lens, fused silica PO/CX, 50 dia, FL 150, AR 1064
Each
$265.00
3 wk
FD-FS-50-200-F
Focus doublet, fused silica, 50 dia, FL 200, AR 1030-1090
Each
$610.00
6 wk
TM-FS-25-45-Y
Turning mirror, 45 deg HR 1064, FS, 1.0 in dia x 0.25 thk
Each
$148.00
3 wk
OC-LP250-Y
Output coupler, LP-250, 1064
Each
$420.00
4 wk
PW-105-3-Y
Protective window, f-theta, 105 dia x 3 thk, AR 1064
Each
$64.00
2 wk
CO2 optics, 10.6 micron (ZnSe: standard AR, absorption 0.20% max, unless marked LA)
Part no.
Description
Sold as
Price
Lead time
ZPC-38-127-600
ZnSe plano-convex, 38.1 dia, EFL 127.0, ET 6.00
Each
$306.00
3 wk
ZPC-38-127-762
ZnSe plano-convex, 38.1 dia, EFL 127.0, ET 7.62
Each
$318.00
3 wk
ZPC-38-127-762-LA
As above, low absorption AR, 0.13% max
Each
$389.00
4 wk
ZMN-38-127-762
ZnSe meniscus, 38.1 dia, EFL 127.0, ET 7.62
Each
$334.00
3 wk
ZPC-38-191-762
ZnSe plano-convex, 38.1 dia, EFL 190.5, ET 7.62
Each
$318.00
3 wk
ZPC-51-191-965
ZnSe plano-convex, 50.8 dia, EFL 190.5, ET 9.65
Each
$448.00
3 wk
ZMN-51-191-787
ZnSe meniscus, 50.8 dia, EFL 190.5, ET 7.87
Each
$441.00
3 wk
ZMN-51-191-965
ZnSe meniscus, 50.8 dia, EFL 190.5, ET 9.65
Each
$465.00
3 wk
ZMN-51-191-965-LA
As above, low absorption AR, 0.13% max
Each
$548.00
4 wk
ZMN-51-254-965
ZnSe meniscus, 50.8 dia, EFL 254.0, ET 9.65
Each
$465.00
3 wk
MSI-51-508-ES
Mirror, silicon, enhanced silver, 45 deg, 50.8 dia x 5.08 thk
Each
$214.00
3 wk
MSI-51-1016-ES
Mirror, silicon, enhanced silver, 45 deg, 50.8 dia x 10.16
thk
Each
$235.00
3 wk
MSI-51-1016-PR
Phase retarder, silicon, 90 deg, 45 deg AOI, 50.8 dia x
10.16 thk
Each
$342.00
5 wk
MCU-51-1016-AU
Mirror, copper, gold coated, 45 deg, 50.8 dia x 10.16 thk
Each
$268.00
3 wk
Freight prepaid on orders over $1,500.00, otherwise $24.00 flat. No minimum order. Net 30. Used ZnSe optics may be returned to us for
disposal at no charge.

--- page 3 of 4 ---
CARRICK CUTTING & WELDING SUPPLY
Florence, KY  |  Order desk: orders@carrickcws.com
Contract price list MTC-2026 rev 2 for Millbrandt Turbine Components. Effective 1 July to 31 December 2026.
Part no.
Description
Sold as
Price
Lead time
CN-D15
Nozzle, drill, copper, 1.5 mm
Bag of 10
$46.00
Stock, 1 wk
CN-D10
Nozzle, drill, copper, 1.0 mm
Bag of 10
$49.00
Stock, 1 wk
CN-C15
Nozzle, CO2 cut, 1.5 mm
Bag of 10
$58.00
Stock, 1 wk
CN-C20
Nozzle, CO2 cut, 2.0 mm
Bag of 10
$58.00
Stock, 1 wk
CN-C25
Nozzle, CO2 cut, 2.5 mm
Bag of 10
$58.00
Stock, 1 wk
CH-CER-28
Ceramic nozzle holder, CO2 head
Each
$42.00
Stock, 1 wk
WN-CX-08
Coax shield nozzle, weld head
Each
$27.50
Stock, 1 wk
XJ-INS-2
Crossjet insert
Each
$88.00
2 wk
XJ-ASM-2
Crossjet assembly, complete
Each
$415.00
4 wk
LS-PT-200
Lens seal ring, PTFE, 2.0 in
Bag of 10
$32.00
Stock, 1 wk
PF-BP-01
Purge filter, beam path, CO2
Each
$61.00
2 wk
HS-CBL-3M
Height sensor cable, LC-01 head
Each
$212.00
2 wk
Freight $18.50 flat per order. Minimum order $100.00. Net 30.

--- page 4 of 4 ---
Brennet Scientific
Laboratory and cleanroom supply  |  Indianapolis, IN
Customer quote 2026-77310-D, Millbrandt Turbine Components, dept 2140. Quoted 10/01/2026, good through 12/31/2026. Order
desk: quotes@brennetsci.com
Cat. no.
Description
Sold as
Price
Lead time
BR-PF10-5
Particulate filter, 5 micron, 10 in
Case of 6
$51.00
Stock, 1 wk
BR-PF20-5
Particulate filter, 5 micron, 20 in
Case of 6
$84.00
Stock, 1 wk
BR-CHI-1L
Chiller inhibitor/biocide, 1 L, fiber and CO2 loops
Bottle
$36.50
Stock, 1 wk
BR-AC-S500
Acetone, spectro grade, 500 mL
Bottle
$31.40
Stock, 1 wk
BR-ME-S500
Methanol, spectro grade, 500 mL
Bottle
$29.80
Stock, 1 wk
BR-LT-46
Lens tissue, 4 x 6 in, book of 50
Case of 10
$78.00
Stock, 1 wk
BR-SW-PE100
Swab, polyester, cleanroom, bag of 100
Bag
$24.60
Stock, 1 wk
BR-BP-20
Alignment burn paper, 1064, 20 sheets
Pack
$41.00
Stock, 1 wk
BR-BP-20C
Alignment burn paper, 10.6 micron, 20 sheets
Pack
$44.00
Stock, 1 wk
BR-GN-L100
Gloves, nitrile, powder-free, L, box of 100
Box
$17.90
Stock, 1 wk
BR-PO-03
ZnSe lens polish, 0.3 micron alumina, 120 mL
Bottle
$33.00
Stock, 1 wk
BR-CS-10
Conductivity standard, 10 uS/cm, 250 mL
Bottle
$39.00
Stock, 1 wk
BR-IRC-0817
IR viewing card, 800-1700 nm
Each
$72.00
Stock, 1 wk
BR-EW-7YF
Laser eyewear, OD 7+ at 900-1100 nm
Pair
$189.00
2 wk
BR-EW-5CO2
Laser eyewear, OD 5+ at 10.6 micron
Pair
$96.00
Stock, 1 wk
Freight free on orders of $300.00 or more, otherwise $22.00.
Acetone and methanol: UN1090 / UN1230, Class 3 flammable. Ground only. Hazmat fee $34.50 per order that contains either one.
Dated products ship with at least 18 months remaining. Net 30.
```
