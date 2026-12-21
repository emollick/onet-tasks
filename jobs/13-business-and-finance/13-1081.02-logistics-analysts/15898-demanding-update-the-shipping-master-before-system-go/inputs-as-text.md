# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-12-10\_Carpenter\_TMS\_load.eml

[Open the file](inputs/2026-12-10_Carpenter_TMS_load.eml) · email, 1 KB

```
From: Brenda Carpenter <bcarpenter@ristcanyoninst.com>
To: Jacob Little <jlittle@ristcanyoninst.com>
Cc: Theresa Ward <tward@ristcanyoninst.com>, <>
Date: Thu, 10 Dec 2026 16:05:00 -0700
Subject: Shipping master: how the TMS load reads it

Jacob,

For your planning, this is what the loader does with the shipping master.

1. It reads the .db file directly. Table and column names have to stay as they are. Added rows are fine.
2. It takes the open row for each active item and level. If it finds two open rows for the same item and level, it rejects the item.
3. An active item with no EA row is rejected.
4. It takes every open haz_profile row for the item and prints the carrier paperwork from those rows. It does not look at anything else to decide whether a shipment is hazardous.
5. ltl_class goes straight onto the bill of lading.
6. It brings over shipment_line with the packaging revision it points to. Jacqueline's group will use that link for 2026 weight disputes with the carriers, so it has to show what actually shipped.

I run the load from the copy you deliver on Friday 18 December. Go-live is Monday 4 January. After that date corrections go through the TMS change queue, which takes about a week each.

Brenda Carpenter
IT Applications Manager
```

## 2026-12-11\_Yazzie\_dimensioning\_export.eml

[Open the file](inputs/2026-12-11_Yazzie_dimensioning_export.eml) · email, 1 KB

```
From: Billy Yazzie <byazzie@ristcanyoninst.com>
To: Jacob Little <jlittle@ristcanyoninst.com>
Cc: Theresa Ward <tward@ristcanyoninst.com>
Date: Fri, 11 Dec 2026 07:42:00 -0700
Subject: Dimensioning export, all nine sessions

Jacob,

Export from the dimensioner is in the folder. Nine sessions, 30 November to 10 December. Graciela Okafor (GO) and I did all of it.

How we did it, so you can read the file:

- Every active part, one single and one case if it comes in a case. No pallets.
- We pulled whatever was at the front of the rack and scanned the lot off the label. Parts with more than one lot on the shelf, you get the one we grabbed.
- Cases went over the right way up. Singles went over whichever way they sat.
- The 12 inch, 10 lb block goes over first and last in each session. Those lines are in the file as CALBLK-12.
- Where we ran something twice the second line says rescan.

Kits were measured packed and sealed. The table will take long items but not the tripods in one go, so those were re-seated.

The dimensioner goes out for its annual service on Monday and is back on 22 December. If you want anything run again after that, give me the part and lot number.

Billy Yazzie
Shipping and Receiving Lead
```

## ECN\_register\_2026.pdf

[Open the file](inputs/ECN_register_2026.pdf) · PDF, 27 KB

```
--- page 1 of 16 ---
ECN register 2026, printed 9 Dec 2026
Page 1
RIST CANYON INSTRUMENTS, INC.
Engineering Change Notice 26-003
Carton change, EN-1412 enclosure
ECN no.
26-003
Issued
2026-01-21
Status
IMPLEMENTED
Planned break-in
2026-03-02
Originator
S. Papadakis, Packaging Engineering
Form
F-ENG-014 rev 6
Description of change
Vendor carton deepened to take the 10 in. back panel. Spec PS-EN1412-B issued to vendor; goods received to the old
carton until vendor stock is used.
Packaging specification
Item
Level
Qty
ea
Present L x W x H (in)
Present
gross (lb)
New
qty ea
New L x W x H (in)
New gross
(lb)
TI x HI
EN-1412
EA
1
16.0 x 14.0 x 8.0
11.00
1
16.0 x 14.0 x 10.0
11.70
EN-1412
CS
2
16.6 x 14.6 x 16.6
23.80
2
16.6 x 14.6 x 20.6
25.40
6 x 2
Remarks
Master updated 10 Mar 2026 (J. Little).
Approvals: S. Papadakis (Packaging Engineering)   V. Myers (Operations)

--- page 2 of 16 ---
ECN register 2026, printed 9 Dec 2026
Page 2
RIST CANYON INSTRUMENTS, INC.
Engineering Change Notice 26-008
Carton change, 200 ft vented cable
ECN no.
26-008
Issued
2026-02-11
Status
IMPLEMENTED
Planned break-in
2026-04-06
Originator
S. Papadakis, Packaging Engineering
Form
F-ENG-014 rev 6
Description of change
Coil former added; carton height increased.
Packaging specification
Item
Level
Qty
ea
Present L x W x H (in)
Present
gross (lb)
New
qty ea
New L x W x H (in)
New gross
(lb)
TI x HI
CB-200
EA
1
14.0 x 14.0 x 4.0
7.30
1
14.0 x 14.0 x 4.6
7.40
CB-200
CS
4
14.6 x 14.6 x 16.6
30.40
4
14.6 x 14.6 x 19.0
30.90
6 x 2
Remarks
Master updated 14 Apr 2026 (J. Little).
Approvals: S. Papadakis (Packaging Engineering)   V. Myers (Operations)

--- page 3 of 16 ---
ECN register 2026, printed 9 Dec 2026
Page 3
RIST CANYON INSTRUMENTS, INC.
Engineering Change Notice 26-011
Label artwork, serial label LBL-0102
ECN no.
26-011
Issued
2026-02-19
Status
IMPLEMENTED
Planned break-in
2026-03-16
Originator
S. Papadakis, Packaging Engineering
Form
F-ENG-014 rev 6
Description of change
Address block and web address updated. No change to size or position.
Remarks
No change to packaging or product.
Approvals: S. Papadakis (Packaging Engineering)   V. Myers (Operations)

--- page 4 of 16 ---
ECN register 2026, printed 9 Dec 2026
Page 4
RIST CANYON INSTRUMENTS, INC.
Engineering Change Notice 26-014
Compact carton, LV-110 to LV-140
ECN no.
26-014
Issued
2026-03-12
Status
APPROVED
Planned break-in
2026-05-18
Originator
S. Papadakis, Packaging Engineering
Form
F-ENG-014 rev 6
Description of change
Foam block replaced by folded corrugate cradle. Retail carton reduced in width and height; master case count stays at 12.
Spec suffix B.
Packaging specification
Item
Level
Qty
ea
Present L x W x H (in)
Present
gross (lb)
New
qty ea
New L x W x H (in)
New gross
(lb)
TI x HI
LV-110
EA
1
14.0 x 6.0 x 4.0
2.10
1
14.0 x 4.5 x 3.5
1.90
LV-110
CS
12
18.6 x 14.6 x 16.6
26.80
12
14.6 x 14.1 x 14.6
24.20
6 x 3
LV-120
EA
1
14.0 x 6.0 x 4.0
2.30
1
14.0 x 4.5 x 3.5
2.10
LV-120
CS
12
18.6 x 14.6 x 16.6
29.20
12
14.6 x 14.1 x 14.6
26.60
6 x 3
LV-130
EA
1
14.0 x 6.0 x 4.0
2.60
1
14.0 x 4.5 x 3.5
2.40
LV-130
CS
12
18.6 x 14.6 x 16.6
32.80
12
14.6 x 14.1 x 14.6
30.20
6 x 3
LV-140
EA
1
14.0 x 6.0 x 4.0
2.90
1
14.0 x 4.5 x 3.5
2.60
LV-140
CS
12
18.6 x 14.6 x 16.6
36.40
12
14.6 x 14.1 x 14.6
32.60
6 x 3
Remarks
Remaining A cartons to be used up by item; production to switch each item as its carton stock runs out.
Approvals: S. Papadakis (Packaging Engineering)   V. Myers (Operations)

--- page 5 of 16 ---
ECN register 2026, printed 9 Dec 2026
Page 5
RIST CANYON INSTRUMENTS, INC.
Engineering Change Notice 26-018
Event recorder module, RG-20L and RG-30L
ECN no.
26-018
Issued
2026-03-18
Status
APPROVED
Planned break-in
2026-04-06
Originator
S. Papadakis, Packaging Engineering
Form
F-ENG-014 rev 6
Description of change
Wired pulse board PCB-1109 replaced by event recorder module ASM-2207. Unit now logs without an external logger.
Fits existing housing.
Remarks
No change to carton, outer dimensions or published weight.
Approvals: S. Papadakis (Packaging Engineering)   V. Myers (Operations)

--- page 6 of 16 ---
ECN register 2026, printed 9 Dec 2026
Page 6
RIST CANYON INSTRUMENTS, INC.
Engineering Change Notice 26-019
Corner protection, TL-300 and TL-310
ECN no.
26-019
Issued
2026-04-08
Status
APPROVED
Planned break-in
2026-06-15
Originator
S. Papadakis, Packaging Engineering
Form
F-ENG-014 rev 6
Description of change
End caps added after drop-test failures on the Laramie return. Carton height increases. Spec suffix B.
Packaging specification
Item
Level
Qty
ea
Present L x W x H (in)
Present
gross (lb)
New
qty ea
New L x W x H (in)
New gross
(lb)
TI x HI
TL-300
EA
1
17.0 x 14.0 x 8.0
11.80
1
17.0 x 14.0 x 9.2
12.50
TL-300
CS
2
17.6 x 14.6 x 16.6
25.70
2
17.6 x 14.6 x 19.0
27.20
6 x 2
TL-310
EA
1
17.0 x 14.0 x 8.0
12.00
1
17.0 x 14.0 x 9.2
12.60
TL-310
CS
2
17.6 x 14.6 x 16.6
26.10
2
17.6 x 14.6 x 19.0
27.40
6 x 2
Remarks
Case count unchanged.
Approvals: S. Papadakis (Packaging Engineering)   V. Myers (Operations)

--- page 7 of 16 ---
ECN register 2026, printed 9 Dec 2026
Page 7
RIST CANYON INSTRUMENTS, INC.
Engineering Change Notice 26-022
Power source change, LV-310 and LV-320
ECN no.
26-022
Issued
2026-04-30
Status
APPROVED
Planned break-in
2026-07-13
Originator
S. Papadakis, Packaging Engineering
Form
F-ENG-014 rev 6
Description of change
Primary cell BP-36C replaced by alkaline holder BP-A3AA. Firmware power budget confirmed for 24 months at 15 min
interval.
Remarks
Carton and weight unchanged within tolerance. Dangerous goods classification no longer applies from break-in: Logistics
to remove UN3091 from LV-310 and LV-320.
Approvals: S. Papadakis (Packaging Engineering)   V. Myers (Operations)

--- page 8 of 16 ---
ECN register 2026, printed 9 Dec 2026
Page 8
RIST CANYON INSTRUMENTS, INC.
Engineering Change Notice 26-023
Case count, quart calibration solutions
ECN no.
26-023
Issued
2026-05-06
Status
APPROVED
Planned break-in
2026-07-06
Originator
S. Papadakis, Packaging Engineering
Form
F-ENG-014 rev 6
Description of change
Distributor request: quart case reduced from 12 to 6 bottles. Bottle, cap and label unchanged. Spec suffix B at contract
filler.
Packaging specification
Item
Level
Qty
ea
Present L x W x H (in)
Present
gross (lb)
New
qty ea
New L x W x H (in)
New gross
(lb)
TI x HI
SL-4Q
CS
12
15.8 x 12.0 x 9.2
29.72
6
12.0 x 8.2 x 9.2
15.26
17 x 5
SL-7Q
CS
12
15.8 x 12.0 x 9.2
29.72
6
12.0 x 8.2 x 9.2
15.26
17 x 5
SL-10Q
CS
12
15.8 x 12.0 x 9.2
29.72
6
12.0 x 8.2 x 9.2
15.26
17 x 5
Remarks
SL-C1Q stays at 12. Filler to run out existing 12-count cases.
Approvals: S. Papadakis (Packaging Engineering)   V. Myers (Operations)

--- page 9 of 16 ---
ECN register 2026, printed 9 Dec 2026
Page 9
RIST CANYON INSTRUMENTS, INC.
Engineering Change Notice 26-025
Firmware 4.12, TL family
ECN no.
26-025
Issued
2026-05-20
Status
IMPLEMENTED
Planned break-in
2026-06-01
Originator
S. Papadakis, Packaging Engineering
Form
F-ENG-014 rev 6
Description of change
GNSS time sync fix.
Remarks
No change to hardware or packaging.
Approvals: S. Papadakis (Packaging Engineering)   V. Myers (Operations)

--- page 10 of 16 ---
ECN register 2026, printed 9 Dec 2026
Page 10
RIST CANYON INSTRUMENTS, INC.
Engineering Change Notice 26-027
Molded pulp pack-out, SN-610 and SN-620
ECN no.
26-027
Issued
2026-06-17
Status
APPROVED
Planned break-in
2026-09-08
Originator
S. Papadakis, Packaging Engineering
Form
F-ENG-014 rev 6
Description of change
Plastic transit case withdrawn as standard and offered as an accessory. Standard pack-out becomes molded pulp in
double-wall carton. Spec suffix B.
Packaging specification
Item
Level
Qty
ea
Present L x W x H (in)
Present
gross (lb)
New
qty ea
New L x W x H (in)
New gross
(lb)
TI x HI
SN-610
EA
1
24.0 x 14.0 x 9.0
21.40
1
24.0 x 10.5 x 7.5
13.20
6 x 7
SN-620
EA
1
24.0 x 14.0 x 9.0
22.60
1
24.0 x 10.5 x 7.5
13.80
6 x 7
Remarks
SN-630 and SN-650 keep the transit case.
Approvals: S. Papadakis (Packaging Engineering)   V. Myers (Operations)

--- page 11 of 16 ---
ECN register 2026, printed 9 Dec 2026
Page 11
RIST CANYON INSTRUMENTS, INC.
Engineering Change Notice 26-029
Carton change, RG-30 rain gauge
ECN no.
26-029
Issued
2026-07-01
Status
VOID
Planned break-in
2026-08-03
Originator
S. Papadakis, Packaging Engineering
Form
F-ENG-014 rev 6
Description of change
Taller carton to take the bird spike ring assembled. Spec suffix B.
Packaging specification
Item
Level
Qty
ea
Present L x W x H (in)
Present
gross (lb)
New
qty ea
New L x W x H (in)
New gross
(lb)
TI x HI
RG-30
EA
1
18.0 x 14.0 x 14.0
12.40
1
18.0 x 14.0 x 18.0
14.60
6 x 3
Remarks
VOID 12 Aug 2026. Replaced by ECN 26-036. No B cartons were released.
Approvals: S. Papadakis (Packaging Engineering)   V. Myers (Operations)

--- page 12 of 16 ---
ECN register 2026, printed 9 Dec 2026
Page 12
RIST CANYON INSTRUMENTS, INC.
Engineering Change Notice 26-031
High-capacity pack, satellite telemetry
ECN no.
26-031
Issued
2026-07-08
Status
APPROVED
Planned break-in
2026-08-17
Originator
S. Papadakis, Packaging Engineering
Form
F-ENG-014 rev 6
Description of change
Pack BP-1441 (14.4 V 6.8 Ah) replaced by BP-1442 (14.4 V 7.8 Ah) in power tray ASM-2311 and wherever BP-1441 is
supplied as a spare. Same footprint and connector.
Remarks
UN number unchanged. Carton unchanged; unit weight up 0.1 lb. BP-1441 stays available for field service until stock is
used.
Approvals: S. Papadakis (Packaging Engineering)   V. Myers (Operations)

--- page 13 of 16 ---
ECN register 2026, printed 9 Dec 2026
Page 13
RIST CANYON INSTRUMENTS, INC.
Engineering Change Notice 26-033
Slim carton, HB-10 and HB-20
ECN no.
26-033
Issued
2026-07-22
Status
APPROVED
Planned break-in
2027-01-18
Originator
S. Papadakis, Packaging Engineering
Form
F-ENG-014 rev 6
Description of change
Handheld carton reduced and case count raised from 12 to 16. Tooling on order. Spec suffix B.
Packaging specification
Item
Level
Qty
ea
Present L x W x H (in)
Present
gross (lb)
New
qty ea
New L x W x H (in)
New gross
(lb)
TI x HI
HB-10
EA
1
10.0 x 7.0 x 4.0
1.80
1
9.0 x 6.5 x 3.0
1.60
HB-10
CS
12
20.6 x 14.6 x 12.6
23.10
16
18.6 x 13.6 x 12.6
27.00
6 x 4
HB-20
EA
1
10.0 x 7.0 x 4.0
1.90
1
9.0 x 6.5 x 3.0
1.70
HB-20
CS
12
20.6 x 14.6 x 12.6
24.30
16
18.6 x 13.6 x 12.6
28.60
6 x 4
Remarks
Break-in follows delivery of tooling.
Approvals: S. Papadakis (Packaging Engineering)   V. Myers (Operations)

--- page 14 of 16 ---
ECN register 2026, printed 9 Dec 2026
Page 14
RIST CANYON INSTRUMENTS, INC.
Engineering Change Notice 26-036
Carton change, RG-30 rain gauge
ECN no.
26-036
Issued
2026-08-12
Status
APPROVED
Planned break-in
2026-08-31
Originator
S. Papadakis, Packaging Engineering
Form
F-ENG-014 rev 6
Description of change
Replaces ECN 26-029. Spike ring ships nested, so the carton grows less than first specified. Spec suffix C.
Packaging specification
Item
Level
Qty
ea
Present L x W x H (in)
Present
gross (lb)
New
qty ea
New L x W x H (in)
New gross
(lb)
TI x HI
RG-30
EA
1
18.0 x 14.0 x 14.0
12.40
1
18.0 x 14.0 x 16.0
13.10
6 x 3
Remarks
RG-30L not affected.
Approvals: S. Papadakis (Packaging Engineering)   V. Myers (Operations)

--- page 15 of 16 ---
ECN register 2026, printed 9 Dec 2026
Page 15
RIST CANYON INSTRUMENTS, INC.
Engineering Change Notice 26-038
Alternate supplier, desiccant cartridge SR-DES
ECN no.
26-038
Issued
2026-09-30
Status
IMPLEMENTED
Planned break-in
2026-10-12
Originator
S. Papadakis, Packaging Engineering
Form
F-ENG-014 rev 6
Description of change
Second source approved to the same drawing.
Remarks
No change to part, carton or weight.
Approvals: S. Papadakis (Packaging Engineering)   V. Myers (Operations)

--- page 16 of 16 ---
ECN register 2026, printed 9 Dec 2026
Page 16
RIST CANYON INSTRUMENTS, INC.
Engineering Change Notice 26-040
Reusable crate, sounding weights 50 and 75 lb
ECN no.
26-040
Issued
2026-11-18
Status
IN REVIEW
Planned break-in
to be set
Originator
S. Papadakis, Packaging Engineering
Form
F-ENG-014 rev 6
Description of change
Proposal to replace nailed crate with reusable plywood crate. Trial crates ordered.
Packaging specification
Item
Level
Proposed L x W x H (in)
Proposed gross (lb)
SW-50
EA
24.0 x 10.0 x 9.0
52.10
SW-75
EA
28.0 x 11.0 x 10.0
78.00
Remarks
Awaiting freight cost estimate and drop test.
Approvals: not yet approved
```

## RCI\_shipping\_master.db

[Open the file](inputs/RCI_shipping_master.db) · SQLite database, 296 KB

**Table: item** (158 rows)

| item\_no | descr | family | make\_buy | status | superseded\_by | created\_on |
|---|---|---|---|---|---|---|
| BP-1441 | Pack, satellite telemetry 14.4 V | BP | B | A | BP-1442 | 2023-09-28 |
| BP-1442 | Pack, satellite telemetry 14.4 V, hi-cap | BP | B | A |   | 2026-08-11 |
| BP-2560 | Pack, alpine 25.6 V | BP | B | A |   | 2022-07-03 |
| BP-36AA | Cell, 3.6 V AA, replacement | BP | B | A |   | 2024-09-02 |
| BP-36C | Cell, 3.6 V C, replacement | BP | B | A |   | 2023-10-10 |
| BP-36D | Cell, 3.6 V D, replacement | BP | B | A |   | 2022-10-21 |
| BP-36DD | Pack, 3.6 V twin D, SN-650 | BP | B | A |   | 2023-01-02 |
| BP-37H | Pack, handheld 3.7 V | BP | B | A |   | 2023-11-05 |
| BP-72H | Pack, 7.2 V | BP | B | A |   | 2022-08-02 |
| BP-A3AA | Pack, alkaline 3xAA holder | BP | B | A |   | 2023-12-15 |
| BP-A4D | Pack, alkaline 4xD | BP | B | A |   | 2023-07-14 |
| BP-SLA12 | Battery, sealed lead-acid 12 V 12 Ah | BP | B | A |   | 2023-07-24 |
| CB-050 | Cable, vented, polyurethane, 50 ft coil | CB | M | A |   | 2023-08-02 |
| CB-050N | Cable, non-vented, 50 ft coil | CB | M | A |   | 2023-10-19 |
| CB-100 | Cable, vented, polyurethane, 100 ft coil | CB | M | A |   | 2023-09-20 |

… (143 more rows in the original file)

**Table: pack\_level** (347 rows)

| rev\_id | item\_no | level | qty\_ea | len\_in | wid\_in | hgt\_in | gross\_lb | ti | hi | gtin | eff\_from | eff\_to | src | upd\_by | upd\_on |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4001 | BP-1441 | EA | 1 | 9 | 6 | 4.5 | 1.72 |   |   | 811420700131 | 2023-09-28 |   | VENDOR | jlittle | 2023-09-28 |
| 4002 | BP-1441 | CS | 8 | 18.6 | 12.6 | 9.6 | 14.96 |   |   | 10811420700138 | 2023-09-28 |   | MEAS | byazzie | 2023-09-28 |
| 4003 | BP-2560 | EA | 1 | 14 | 10 | 7 | 9.4 |   |   | 811420700155 | 2022-07-03 |   | MEAS | jlittle | 2022-07-03 |
| 4004 | BP-36AA | EA | 1 | 3.5 | 2.5 | 1.2 | 0.09 |   |   | 811420700179 | 2024-09-02 |   | MEAS | byazzie | 2024-09-02 |
| 4005 | BP-36AA | CS | 50 | 18.1 | 13.1 | 3 | 5.3 |   |   | 10811420700176 | 2024-09-02 |   | MEAS | jlittle | 2024-09-02 |
| 4006 | BP-36C | EA | 1 | 4 | 3 | 1.6 | 0.16 |   |   | 811420700186 | 2023-10-10 |   | MEAS | byazzie | 2023-10-10 |
| 4007 | BP-36C | CS | 40 | 16.6 | 15.6 | 3.8 | 7.2 |   |   | 10811420700183 | 2023-10-10 |   | MEAS | byazzie | 2023-10-10 |
| 4009 | BP-36D | EA | 1 | 4.5 | 3 | 2 | 0.26 |   |   | 811420700193 | 2022-10-21 |   | MEAS | jlittle | 2022-10-21 |
| 4011 | BP-36D | CS | 32 | 18.6 | 12.6 | 4.6 | 9.22 |   |   | 10811420700190 | 2022-10-21 |   | MEAS | jlittle | 2022-10-21 |
| 4013 | BP-36DD | EA | 1 | 7.5 | 4 | 3 | 0.62 |   |   | 811420700209 | 2023-01-02 |   | VENDOR | jlittle | 2023-01-02 |
| 4014 | BP-36DD | CS | 12 | 15.6 | 12.6 | 6.6 | 8.34 |   |   | 10811420700206 | 2023-01-02 |   | VENDOR | jlittle | 2023-01-02 |
| 4015 | BP-37H | EA | 1 | 5 | 4 | 2 | 0.31 |   |   | 811420700216 | 2023-11-05 |   | MEAS | byazzie | 2023-11-05 |
| 4017 | BP-37H | CS | 24 | 16.6 | 15.6 | 4.6 | 8.34 |   |   | 10811420700213 | 2023-11-05 |   | MEAS | byazzie | 2023-11-05 |
| 4018 | BP-72H | EA | 1 | 6 | 4.5 | 3 | 0.74 |   |   | 811420700223 | 2022-08-02 |   | MEAS | jlittle | 2022-08-02 |
| 4019 | BP-72H | CS | 12 | 14.1 | 12.6 | 6.6 | 9.78 |   |   | 10811420700220 | 2022-08-02 |   | VENDOR | jlittle | 2022-08-02 |

… (332 more rows in the original file)

**Table: pack\_level\_audit** (16 rows)

| audit\_id | rev\_id | changed\_on | changed\_by | change\_type | field | old\_value | new\_value | basis |
|---|---|---|---|---|---|---|---|---|
| 1 | 4063 | 2025-02-18 | jlittle | CORR | gross\_lb | 18.0 | 10.8 | keyed in error; reweighed |
| 2 | 4326 | 2025-03-04 | jlittle | CORR | len\_in | 41.6 | 14.6 | transposed digits |
| 3 | 4412 | 2025-06-12 | jlittle | CORR | hgt\_in | 21.0 | 12.0 | transposed digits |
| 4 | 4120 | 2025-09-09 | jlittle | CORR | gross\_lb | 13.0 | 31.0 | transposed digits; W&amp;I cert |
| 5 | 4097 | 2026-03-10 | jlittle | CLOSE | eff\_to |   | 2026-03-09 | ECN 26-003 |
| 6 | 4098 | 2026-03-10 | jlittle | CLOSE | eff\_to |   | 2026-03-09 | ECN 26-003 |
| 7 | 4099 | 2026-03-10 | jlittle | CLOSE | eff\_to |   | 2026-03-09 | ECN 26-003 |
| 8 | 4100 | 2026-03-10 | jlittle | NEWREV |   |   |   | ECN 26-003 |
| 9 | 4101 | 2026-03-10 | jlittle | NEWREV |   |   |   | ECN 26-003 |
| 10 | 4102 | 2026-03-10 | jlittle | NEWREV |   |   |   | ECN 26-003 |
| 11 | 4051 | 2026-04-14 | jlittle | CLOSE | eff\_to |   | 2026-04-13 | ECN 26-008 |
| 12 | 4052 | 2026-04-14 | jlittle | CLOSE | eff\_to |   | 2026-04-13 | ECN 26-008 |
| 13 | 4053 | 2026-04-14 | jlittle | CLOSE | eff\_to |   | 2026-04-13 | ECN 26-008 |
| 14 | 4055 | 2026-04-14 | jlittle | NEWREV |   |   |   | ECN 26-008 |
| 15 | 4056 | 2026-04-14 | jlittle | NEWREV |   |   |   | ECN 26-008 |

… (1 more rows in the original file)

**Table: gtin\_register** (282 rows)

| gtin | level | status | item\_no | assigned\_on | closed\_on | remark |
|---|---|---|---|---|---|---|
| 811420700131 | EA | ASSIGNED | BP-1441 | 2023-09-28 |   |   |
| 10811420700138 | CS | ASSIGNED | BP-1441 | 2023-09-28 |   |   |
| 811420700155 | EA | ASSIGNED | BP-2560 | 2022-07-03 |   |   |
| 811420700179 | EA | ASSIGNED | BP-36AA | 2024-09-02 |   |   |
| 10811420700176 | CS | ASSIGNED | BP-36AA | 2024-09-02 |   |   |
| 811420700186 | EA | ASSIGNED | BP-36C | 2023-10-10 |   |   |
| 10811420700183 | CS | ASSIGNED | BP-36C | 2023-10-10 |   |   |
| 811420700193 | EA | ASSIGNED | BP-36D | 2022-10-21 |   |   |
| 10811420700190 | CS | ASSIGNED | BP-36D | 2022-10-21 |   |   |
| 811420700209 | EA | ASSIGNED | BP-36DD | 2023-01-02 |   |   |
| 10811420700206 | CS | ASSIGNED | BP-36DD | 2023-01-02 |   |   |
| 811420700216 | EA | ASSIGNED | BP-37H | 2023-11-05 |   |   |
| 10811420700213 | CS | ASSIGNED | BP-37H | 2023-11-05 |   |   |
| 811420700223 | EA | ASSIGNED | BP-72H | 2022-08-02 |   |   |
| 10811420700220 | CS | ASSIGNED | BP-72H | 2022-08-02 |   |   |

… (267 more rows in the original file)

**Table: haz\_profile** (52 rows)

| haz\_id | item\_no | un\_no | haz\_class | batt\_config | max\_rating | rating\_uom | air\_section | gnd\_basis | eff\_from | eff\_to | reviewed\_by | reviewed\_on | remark |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 701 | BP-1441 | UN3480 | 9 | ALONE | 97.9 | Wh | IB | EXC | 2023-09-28 |   | rrahman | 2025-04-22 |   |
| 702 | BP-2560 | UN3480 | 9 | ALONE | 384 | Wh | IA | FULL | 2022-07-03 |   | rrahman | 2025-04-22 |   |
| 703 | BP-36AA | UN3090 | 9 | ALONE | 9.4 | Wh | IB | EXC | 2024-09-02 |   | rrahman | 2025-04-22 |   |
| 704 | BP-36C | UN3090 | 9 | ALONE | 30.6 | Wh | IB | EXC | 2023-10-10 |   | rrahman | 2025-04-22 |   |
| 705 | BP-36D | UN3090 | 9 | ALONE | 52.2 | Wh | IB | EXC | 2022-10-21 |   | rrahman | 2025-04-22 |   |
| 706 | BP-36DD | UN3090 | 9 | ALONE | 104.4 | Wh | IA | HWY | 2023-01-02 |   | rrahman | 2025-04-22 |   |
| 707 | BP-37H | UN3480 | 9 | ALONE | 19.2 | Wh | IB | EXC | 2023-11-05 |   | rrahman | 2025-04-22 |   |
| 708 | BP-72H | UN3480 | 9 | ALONE | 50.4 | Wh | IB | EXC | 2022-08-02 |   | rrahman | 2025-04-22 |   |
| 709 | HB-10 | UN3481 | 9 | CONTAINED IN | 19.2 | Wh | II | EXC | 2024-06-02 |   | rrahman | 2025-04-22 |   |
| 710 | HB-20 | UN3481 | 9 | CONTAINED IN | 19.2 | Wh | II | EXC | 2023-04-18 |   | rrahman | 2025-04-22 |   |
| 711 | HB-30 | UN3481 | 9 | CONTAINED IN | 50.4 | Wh | II | EXC | 2025-05-06 |   | rrahman | 2025-04-22 |   |
| 712 | KT-101 | UN3481 | 9 | CONTAINED IN | 19.2 | Wh | II | EXC | 2024-05-01 |   | rrahman | 2025-04-22 |   |
| 713 | KT-102 | UN3091 | 9 | CONTAINED IN | 9.4 | Wh | II | EXC | 2025-02-05 |   | rrahman | 2025-04-22 |   |
| 714 | KT-102 | UN3481 | 9 | CONTAINED IN | 19.2 | Wh | II | EXC | 2025-02-05 |   | rrahman | 2025-04-22 |   |
| 715 | KT-103 | UN3091 | 9 | CONTAINED IN | 9.4 | Wh | II | EXC | 2023-01-04 |   | rrahman | 2025-04-22 |   |

… (37 more rows in the original file)

**Table: ltl\_class** (91 rows)

| item\_no | density\_pcf | nmfc\_class | calc\_on | calc\_by |
|---|---|---|---|---|
| CB-050 | 8.77 | 100 | 2025-03-14 | jlittle |
| CB-050N | 9.42 | 100 | 2025-03-14 | jlittle |
| CB-100 | 9.72 | 100 | 2025-03-14 | jlittle |
| CB-100N | 10.06 | 92.5 | 2025-03-14 | jlittle |
| CB-150 | 5.43 | 175 | 2025-03-14 | jlittle |
| CB-150N | 8.59 | 100 | 2025-03-14 | jlittle |
| CB-200 | 8.54 | 100 | 2026-04-14 | jlittle |
| CB-200N | 9.42 | 100 | 2025-03-14 | jlittle |
| CB-300 | 8.37 | 100 | 2025-03-14 | jlittle |
| CB-300N | 8.17 | 100 | 2025-03-14 | jlittle |
| CB-500 | 10.12 | 92.5 | 2025-03-14 | jlittle |
| CB-500N | 9.52 | 100 | 2025-03-14 | jlittle |
| EN-1008 | 13.79 | 85 | 2025-03-14 | jlittle |
| EN-1008P | 8.71 | 100 | 2025-03-14 | jlittle |
| EN-1210 | 9.54 | 100 | 2025-03-14 | jlittle |

… (76 more rows in the original file)

**Table: shipment\_line** (1,479 rows)

| line\_id | ship\_no | line\_no | ship\_date | mode | scac | dest\_city | dest\_state | item\_no | level | qty | lot | pack\_rev\_id | decl\_wt\_lb | decl\_class |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | SH60121 | 1 | 2026-01-05 | PARCEL | FDEG | Bozeman | MT | SW-30 | CS | 1 | R25-1664 | 4380 | 64.6 |   |
| 2 | SH60121 | 2 | 2026-01-05 | PARCEL | FDEG | Bozeman | MT | TR-GND | CS | 1 | R25-1989 | 4433 | 53.1 |   |
| 3 | SH60122 | 1 | 2026-01-05 | PARCEL | UPSN | Elko | NV | RG-HTR | EA | 1 | L25-1637 | 4235 | 3.3 |   |
| 4 | SH60125 | 1 | 2026-01-06 | LTL | ODFL | Elko | NV | SL-T10 | PL | 1 | R25-1642 | 4273 | 1354.9 | 70 |
| 5 | SH60126 | 1 | 2026-01-06 | PARCEL | FDEG | Bozeman | MT | FL-WAD | EA | 1 | L25-1890 | 4141 | 7.8 |   |
| 6 | SH60129 | 1 | 2026-01-06 | PARCEL | UPSN | Boise | ID | EN-1614P | EA | 1 | L25-1927 | 4111 | 17.3 |   |
| 7 | SH60133 | 1 | 2026-01-07 | PARCEL | UPSN | Duluth | MN | KT-403 | EA | 1 | L25-1915 | 4168 | 29.4 |   |
| 8 | SH60134 | 1 | 2026-01-07 | PARCEL | UPSN | Laramie | WY | LV-110 | EA | 2 | L25-1603 | 4183 | 4.2 |   |
| 9 | SH60135 | 1 | 2026-01-07 | PARCEL | UPSN | Grand Junction | CO | KT-601 | EA | 4 | L25-1497 | 4169 | 152.8 |   |
| 10 | SH60136 | 1 | 2026-01-07 | PARCEL | UPSN | Lincoln | NE | KT-S10 | EA | 1 | L25-1853 | 4177 | 1.9 |   |
| 11 | SH60136 | 2 | 2026-01-07 | PARCEL | UPSN | Lincoln | NE | EN-2016 | CS | 2 | R25-1593 | 4115 | 91.2 |   |
| 12 | SH60136 | 3 | 2026-01-07 | PARCEL | UPSN | Lincoln | NE | TR-15B | EA | 3 | R25-1908 | 4415 | 49.8 |   |
| 13 | SH60138 | 1 | 2026-01-07 | PARCEL | FDEG | Tucson | AZ | TR-15B | CS | 1 | R25-1908 | 4417 | 33.8 |   |
| 14 | SH60139 | 1 | 2026-01-08 | PARCEL | FDEG | Denver | CO | LV-310 | CS | 1 | L25-1722 | 4213 | 27.7 |   |
| 15 | SH60139 | 2 | 2026-01-08 | PARCEL | FDEG | Denver | CO | EN-2016 | CS | 1 | R25-1593 | 4115 | 45.6 |   |

… (1,464 more rows in the original file)

## SC-110\_data\_dictionary\_rev7.docx

[Open the file](inputs/SC-110_data_dictionary_rev7.docx) · Word document, 38 KB

#### Shipping master: data dictionary and house rules

Document SC-110, revision 7, 12 October 2026. Owner: Theresa Ward, Director of Supply Chain. File: RCI_shipping_master.db (SQLite).

##### 1. Tables

| **Table**            | **One row is**                                  | **Notes**                                                                                                                                                                                                            |
|----------------------|-------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **item**             | a sellable part number                          | Synchronised nightly from ERP. status A active, D discontinued. Not maintained by hand.                                                                                                                              |
| **pack_level**       | one packaging revision of one item at one level | EA single unit as shipped, CS master case, PL built pallet. Dimensions in inches, gross weight in lb, both including packaging. qty_ea is the number of single units. ti is cases per layer, hi is layers (PL only). |
| **pack_level_audit** | one change to pack_level                        | CORR, NEWREV or CLOSE, with old and new value and the basis.                                                                                                                                                         |
| **gtin_register**    | one GTIN under our company prefix               | ASSIGNED in use on newly packed goods, CLOSED no longer used on newly packed goods, AVAILABLE not yet used.                                                                                                          |
| **haz_profile**      | one UN number that applies to one item          | See section 4.                                                                                                                                                                                                       |
| **ltl_class**        | one palletized item                             | Density and NMFC class of the open PL row. Overwritten when recalculated; the class used on past shipments is kept on shipment_line.                                                                                 |
| **shipment_line**    | one shipped line since January 2026             | Loaded from the shipping bench.                                                                                                                                                                                      |

##### 2. Packaging revisions

1.  An item has one open row (eff_to blank) at each level it is packed at.

2.  eff_from is the close date of the first lot packed that way, taken from the ERP lot log. For purchased goods the close date is the receipt date. The previous row is closed the day before.

3.  A change to the packaging itself is recorded by closing the open row and adding a new one. An error of record (the goods never were as recorded) is corrected on the existing row, keeping its rev_id. Both are written to pack_level_audit.

4.  shipment_line.pack_rev_id identifies the packaging the goods on that line were actually in. decl_wt_lb and decl_class are what was declared to the carrier on the day and are never altered.

5.  Agreement within 0.3 in. on every edge, and within 3 percent or 0.15 lb of gross weight (whichever is greater), is measurement noise. Leave the record alone. Orientation of the footprint is not significant.

6.  Post measured values where there is a usable measurement, otherwise the specification. src: MEAS measured, VENDOR vendor data, ECN yy-nnn specification, AUDIT carrier measurement, CALC calculated.

##### 3. Pallets, GTINs and freight class

7.  PL rows are calculated, not measured: from the case, or from the single unit where the item has no case. Footprint 48 x 40 in. on a pallet 5.5 in. high weighing 42 lb. Cartons stay upright, do not overhang, and every layer is the same. Pallets are built to no more than 60 in. overall and 2,000 lb gross.

8.  GTINs follow the GS1 General Specifications and the GTIN Management Standard. EA carries a GTIN-12. CS carries a GTIN-14 built on it with an indicator digit. Pallets carry an SSCC only. Take numbers from the AVAILABLE rows. A number is never issued twice. Superseded revisions keep the GTIN they were sold under.

9.  All of our commodities are rated on the full NMFC density scale. density_pcf is gross weight over cube of the PL row, to two decimals; nmfc_class is the class for that density on the scale in force.

##### 4. Dangerous goods profile

The profile describes one EA as it leaves the building. For a kit that is everything in the box. An item with no regulated content has no open row. Profiles are countersigned by Randy Rahman (EHS) before release.

| **Field**                  | **Values**                                                                                                                                                |
|----------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| **un_no, haz_class**       | UN number and hazard class. One open row for each UN number that applies.                                                                                 |
| **batt_config**            | ALONE, PACKED WITH (equipment), CONTAINED IN (equipment). Batteries only.                                                                                 |
| **max_rating, rating_uom** | Rating of the largest single cell or battery in the box, in the measure the regulations limit it by: Wh or g Li.                                          |
| **air_section**            | Section of the IATA packing instruction the goods fall under: II or I for batteries with or in equipment, IA or IB for batteries alone.                   |
| **gnd_basis**              | Relief open to us under 49 CFR 173.185(c). EXC small cell and battery relief, all modes. HWY relief by highway and rail only. FULL none, fully regulated. |
| **eff_from, eff_to**       | From and to dates for the profile. Rows are closed, not deleted.                                                                                          |

##### 5. ERP extracts

- Bill of materials: use_code I is installed in the parent, L is packed loose in the same box. Effectivity runs on the close date of the parent lot, at every level.

- Lot log: pack_spec is the packaging specification the lot was packed to. VENDOR STD means the vendor’s own carton, with no RCI specification. issued_other_ea covers kits, demonstration units and scrap.

## battery\_supplier\_data\_rev9.xlsx

[Open the file](inputs/battery_supplier_data_rev9.xlsx) · Excel workbook, 6 KB

**Sheet: Cells and packs**

| Rist Canyon Instruments - purchased cells and packs, supplier data |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Compiled by Purchasing from supplier datasheets, rev. 9, 24 Aug 2026 |   |   |   |   |   |   |   |   |   |   |
| RCI part | Supplier | Supplier part | Chemistry | Construction | Nominal V | Rated capacity Ah | Energy Wh | Net weight lb | Rechargeable | UN 38.3 report |
| BP-36AA | Tessaly Power | TP-14505E | Lithium thionyl chloride (Li-SOCl2) | single cell, AA | 3.6 | 2.6 | 9.4 | 0.04 | N | TP-383-0214 |
| BP-36C | Tessaly Power | TP-26500E | Lithium thionyl chloride (Li-SOCl2) | single cell, C | 3.6 | 8.5 | 30.6 | 0.11 | N | TP-383-0216 |
| BP-36D | Tessaly Power | TP-34615E | Lithium thionyl chloride (Li-SOCl2) | single cell, D | 3.6 | 14.5 | 52.2 | 0.2 | N | TP-383-0217 |
| BP-36DD | Tessaly Power | TP-34615E-2P | Lithium thionyl chloride (Li-SOCl2) | pack, 2 x D in parallel | 3.6 | 29 | 104.4 | 0.47 | N | TP-383-0231 |
| BP-37H | Norvolt Assembly | NV-1S2P-52 | Lithium ion (NMC) | pack, 1S2P | 3.7 | 5.2 | 19.2 | 0.22 | Y | NV-38-1107 |
| BP-72H | Norvolt Assembly | NV-2S2P-70 | Lithium ion (NMC) | pack, 2S2P | 7.2 | 7 | 50.4 | 0.55 | Y | NV-38-1140 |
| BP-1441 | Norvolt Assembly | NV-4S2P-68 | Lithium ion (NMC) | pack, 4S2P | 14.4 | 6.8 | 97.9 | 1.25 | Y | NV-38-1162 |
| BP-1442 | Norvolt Assembly | NV-4S3P-78 | Lithium ion (NMC) | pack, 4S3P | 14.4 | 7.8 | 112.3 | 1.37 | Y | NV-38-1290 |
| BP-2560 | Norvolt Assembly | NV-8S-LFP15 | Lithium ion (LiFePO4) | pack, 8S1P | 25.6 | 15 | 384 | 7.9 | Y | NV-38-1188 |
| BP-A3AA | Colfax Battery Supply | CB-3AA-H | Alkaline (Zn-MnO2) | holder, 3 x AA in series | 4.5 | 2.5 | 11.3 | 0.17 | N | n/a |
| BP-A4D | Colfax Battery Supply | CB-4D-S | Alkaline (Zn-MnO2) | pack, 4 x D in series | 6 | 14 | 84 | 1.32 | N | n/a |
| BP-SLA12 | Colfax Battery Supply | CB-12120 | Sealed lead-acid (AGM) | 12 V block | 12 | 12 | 144 | 8.6 | Y | n/a |

## carrier\_audit\_detail\_2026.csv

[Open the file](inputs/carrier_audit_detail_2026.csv) · CSV table, 26 KB

| scac | ship\_no | line\_no | invoice\_date | level | pieces | decl\_wt\_per\_piece | audited\_wt\_per\_piece | aud\_len\_in | aud\_wid\_in | aud\_hgt\_in | result | adj\_charge\_usd |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UPSN | SH60134 | 1 | 2026-01-12 | EA | 2 | 2.1 | 2.1 | 14.0 | 5.9 | 3.9 | OK | 0 |
| UPSN | SH60133 | 1 | 2026-01-13 | EA | 1 | 29.4 | 29.4 | 26.1 | 20.0 | 14.0 | OK | 0 |
| UPSN | SH60159 | 1 | 2026-01-14 | EA | 1 | 75.0 | 81.4 | 27.0 | 10.0 | 8.9 | RW | 3.95 |
| UPSN | SH60136 | 3 | 2026-01-16 | EA | 3 | 16.6 | 16.6 | 19.0 | 7.4 | 7.3 | OK | 0 |
| FDEG | SH60179 | 1 | 2026-01-16 | EA | 1 | 6.1 | 8.8 | 14.0 | 10.5 | 10.4 | RW | 1.68 |
| UPSN | SH60191 | 1 | 2026-01-17 | CS | 1 | 19.6 | 43.2 | 12.6 | 9.6 | 16.5 | RW | 14.61 |
| FDEG | SH60138 | 1 | 2026-01-19 | CS | 1 | 33.8 | 34.0 | 19.5 | 15.5 | 7.9 | OK | 0 |
| UPSN | SH60147 | 2 | 2026-01-19 | EA | 1 | 6.4 | 6.5 | 13.9 | 12.0 | 7.9 | OK | 0 |
| FDEG | SH60154 | 1 | 2026-01-19 | CS | 1 | 23.8 | 23.8 | 16.7 | 14.7 | 16.6 | OK | 0 |
| FDEG | SH60158 | 1 | 2026-01-19 | EA | 3 | 1.1 | 1.9 | 9.9 | 9.9 | 2.5 | RW | 1.5 |
| UPSN | SH60165 | 1 | 2026-01-19 | EA | 1 | 6.3 | 6.3 | 14.1 | 10.0 | 6.8 | OK | 0 |
| ODFL | SH60174 | 1 | 2026-01-19 | PL | 1 | 1642.0 | 1796.9 | 47.9 | 40.1 | 37.6 | RW | 76.5 |
| UPSN | SH60187 | 1 | 2026-01-20 | EA | 1 | 9.8 | 9.8 | 14.1 | 10.4 | 11.9 | OK | 0 |
| UPSN | SH60136 | 2 | 2026-01-22 | CS | 2 | 45.6 | 45.7 | 22.5 | 21.0 | 20.7 | OK | 0 |
| UPSN | SH60236 | 1 | 2026-01-22 | EA | 3 | 6.1 | 8.8 | 14.0 | 10.5 | 10.5 | RW | 5.04 |
| UPSN | SH60247 | 2 | 2026-01-22 | CS | 1 | 14.2 | 23.6 | 13.7 | 13.6 | 14.5 | RW | 5.85 |
| UPSN | SH60152 | 1 | 2026-01-23 | EA | 3 | 4.6 | 4.6 | 16.1 | 13.1 | 2.9 | OK | 0 |
| SAIA | SH60175 | 1 | 2026-01-23 | PL | 1 | 428.0 | 427.5 | 48.0 | 40.1 | 49.9 | OK | 0 |
| UPSN | SH60233 | 1 | 2026-01-23 | CS | 1 | 8.8 | 8.8 | 10.6 | 10.7 | 10.6 | OK | 0 |
| FDEG | SH60139 | 3 | 2026-01-24 | EA | 1 | 2.6 | 2.6 | 14.1 | 6.1 | 4.0 | OK | 0 |
| FDEG | SH60154 | 2 | 2026-01-24 | EA | 2 | 7.9 | 7.9 | 12.9 | 10.0 | 8.9 | OK | 0 |
| UPSN | SH60167 | 1 | 2026-01-24 | EA | 1 | 9.8 | 9.8 | 27.0 | 26.1 | 3.0 | OK | 0 |
| UPSN | SH60194 | 1 | 2026-01-24 | EA | 3 | 21.7 | 21.6 | 30.0 | 16.1 | 13.9 | OK | 0 |
| UPSN | SH60226 | 1 | 2026-01-24 | CS | 1 | 9.6 | 9.7 | 18.5 | 16.5 | 5.2 | OK | 0 |
| UPSN | SH60163 | 1 | 2026-01-25 | CS | 1 | 29.7 | 29.7 | 15.8 | 12.1 | 9.1 | OK | 0 |
| UPSN | SH60206 | 1 | 2026-01-25 | EA | 1 | 3.2 | 2.3 | 11.9 | 9.1 | 4.4 | RW | 0 |
| FDEG | SH60258 | 1 | 2026-01-25 | EA | 1 | 50.0 | 54.7 | 23.0 | 9.0 | 8.0 | RW | 2.92 |
| FDEG | SH60203 | 1 | 2026-01-26 | EA | 1 | 5.6 | 5.6 | 12.9 | 13.1 | 3.4 | OK | 0 |
| UPSN | SH60199 | 1 | 2026-01-27 | CS | 1 | 29.2 | 29.2 | 18.7 | 14.5 | 16.7 | OK | 0 |
| SAIA | SH60219 | 1 | 2026-01-27 | PL | 1 | 504.6 | 504.0 | 48.0 | 39.9 | 55.3 | OK | 0 |
| UPSN | SH60290 | 2 | 2026-01-27 | EA | 1 | 75.0 | 80.9 | 27.0 | 9.9 | 8.9 | RW | 3.67 |
| ODFL | SH60213 | 1 | 2026-01-28 | PL | 1 | 570.0 | 570.4 | 48.1 | 39.9 | 58.5 | OK | 0 |
| FDEG | SH60222 | 1 | 2026-01-28 | EA | 2 | 11.8 | 11.9 | 16.9 | 14.1 | 8.0 | OK | 0 |
| UPSN | SH60241 | 2 | 2026-01-28 | CS | 3 | 30.3 | 30.1 | 16.6 | 14.6 | 16.6 | OK | 0 |
| SAIA | SH60224 | 1 | 2026-01-29 | PL | 1 | 1980.0 | 1982.6 | 48.0 | 40.0 | 32.6 | OK | 0 |
| UPSN | SH60218 | 1 | 2026-01-31 | EA | 1 | 2.4 | 2.4 | 3.8 | 3.8 | 8.7 | OK | 0 |
| UPSN | SH60250 | 1 | 2026-01-31 | EA | 4 | 21.4 | 21.4 | 23.9 | 14.1 | 9.0 | OK | 0 |
| UPSN | SH60261 | 1 | 2026-01-31 | EA | 3 | 9.8 | 9.8 | 14.0 | 10.5 | 12.1 | OK | 0 |
| UPSN | SH60298 | 1 | 2026-01-31 | EA | 1 | 2.9 | 2.9 | 14.0 | 6.0 | 3.9 | OK | 0 |
| UPSN | SH60339 | 2 | 2026-02-01 | EA | 1 | 6.3 | 6.3 | 14.2 | 10.0 | 6.7 | OK | 0 |
| UPSN | SH60270 | 1 | 2026-02-02 | EA | 1 | 12.0 | 12.0 | 17.0 | 13.9 | 7.9 | OK | 0 |
| UPSN | SH60274 | 1 | 2026-02-03 | EA | 4 | 31.0 | 31.0 | 26.0 | 22.0 | 12.0 | OK | 0 |
| SAIA | SH60324 | 1 | 2026-02-04 | PL | 1 | 697.2 | 696.6 | 48.1 | 40.1 | 55.4 | OK | 0 |
| UPSN | SH60304 | 2 | 2026-02-05 | EA | 1 | 10.4 | 10.3 | 12.0 | 9.1 | 4.0 | OK | 0 |
| UPSN | SH60328 | 2 | 2026-02-05 | EA | 1 | 19.6 | 19.7 | 24.1 | 13.9 | 9.0 | OK | 0 |
| UPSN | SH60361 | 1 | 2026-02-05 | EA | 1 | 2.3 | 2.3 | 14.1 | 5.9 | 4.0 | OK | 0 |
| FDEG | SH60285 | 1 | 2026-02-06 | EA | 1 | 18.1 | 18.1 | 19.9 | 16.1 | 9.0 | OK | 0 |
| UPSN | SH60379 | 1 | 2026-02-06 | EA | 1 | 2.4 | 2.4 | 3.9 | 3.8 | 8.7 | OK | 0 |
| UPSN | SH60315 | 1 | 2026-02-07 | EA | 1 | 4.3 | 4.3 | 44.0 | 5.1 | 2.0 | OK | 0 |
| UPSN | SH60416 | 1 | 2026-02-08 | CS | 1 | 30.6 | 36.6 | 13.1 | 13.0 | 12.7 | RW | 3.71 |
| FDEG | SH60348 | 1 | 2026-02-09 | EA | 1 | 15.9 | 15.9 | 13.1 | 5.9 | 5.0 | OK | 0 |
| UPSN | SH60377 | 1 | 2026-02-10 | CS | 1 | 25.7 | 25.7 | 17.6 | 14.5 | 16.6 | OK | 0 |
| UPSN | SH60410 | 1 | 2026-02-10 | CS | 1 | 33.8 | 33.8 | 19.4 | 15.4 | 8.1 | OK | 0 |
| UPSN | SH60412 | 3 | 2026-02-10 | EA | 1 | 1.9 | 1.9 | 10.0 | 6.9 | 4.1 | OK | 0 |
| UPSN | SH60421 | 1 | 2026-02-10 | CS | 1 | 19.3 | 19.3 | 21.6 | 14.6 | 11.1 | OK | 0 |
| UPSN | SH60372 | 1 | 2026-02-12 | EA | 3 | 16.6 | 16.6 | 18.8 | 7.3 | 7.5 | OK | 0 |
| UPSN | SH60497 | 1 | 2026-02-12 | CS | 2 | 30.8 | 30.6 | 19.7 | 13.4 | 7.6 | OK | 0 |
| UPSN | SH60351 | 1 | 2026-02-13 | CS | 2 | 14.2 | 14.3 | 15.6 | 14.6 | 6.7 | OK | 0 |
| UPSN | SH60383 | 1 | 2026-02-13 | CS | 1 | 29.7 | 29.8 | 15.8 | 12.0 | 9.2 | OK | 0 |

… (377 more rows in the original file)

## dimensioner\_export\_20261130-20261210.csv

[Open the file](inputs/dimensioner_export_20261130-20261210.csv) · CSV table, 18 KB

| session | scan\_ts | operator | item\_label | level | lot | len\_in | wid\_in | hgt\_in | weight\_lb | note |
|---|---|---|---|---|---|---|---|---|---|---|
| D01 | 2026-11-30 08:12:45 | BY | CALBLK-12 | CAL |   | 12.0 | 12.0 | 12.1 | 10.0 |   |
| D01 | 2026-11-30 08:17:24 | BY | KT-S10 | EA | L26-1921 | 10.0 | 8.1 | 5.0 | 1.91 |   |
| D01 | 2026-11-30 08:21:42 | BY | CB-200N | EA | L26-1361 | 14.0 | 13.9 | 3.5 | 6.26 |   |
| D01 | 2026-11-30 08:28:16 | BY | SL-T800 | EA | R26-1698 | 3.3 | 3.2 | 6.9 | 1.26 |   |
| D01 | 2026-11-30 08:32:28 | BY | SR-ANS | CS | L26-1649 | 18.6 | 9.7 | 12.6 | 14.23 |   |
| D01 | 2026-11-30 08:36:57 | BY | SL-4Q | EA | R26-1594 | 8.5 | 3.8 | 3.8 | 2.35 |   |
| D01 | 2026-11-30 08:41:55 | BY | EN-1614 | CS | R26-1654 | 16.7 | 14.6 | 21.1 | 33.96 |   |
| D01 | 2026-11-30 08:46:01 | BY | BP-36D | EA | R26-1837 | 4.6 | 2.0 | 3.0 | 0.25 |   |
| D01 | 2026-11-30 08:49:16 | BY | EN-2420 | EA | R26-1732 | 12.0 | 26.0 | 22.1 | 31.12 |   |
| D01 | 2026-11-30 08:53:43 | BY | EN-2420P | EA | L26-1660 | 25.9 | 22.0 | 14.5 | 38.16 |   |
| D01 | 2026-11-30 08:57:04 | BY | LV-210 | EA | L26-1622 | 16.9 | 6.1 | 5.0 | 4.42 |   |
| D01 | 2026-11-30 09:03:32 | BY | KT-101 | EA | L26-1933 | 16.0 | 20.0 | 10.0 | 9.22 |   |
| D01 | 2026-11-30 09:09:37 | BY | LV-140 | CS | L26-1819 | 14.6 | 14.1 | 14.6 | 32.4 |   |
| D01 | 2026-11-30 09:12:13 | BY | KT-601 | EA | L26-1368 | 13.9 | 20.0 | 28.0 | 38.31 |   |
| D01 | 2026-11-30 09:16:10 | BY | CB-050 | EA | L26-1562 | 10.0 | 10.0 | 2.5 | 1.89 |   |
| D01 | 2026-11-30 09:20:13 | BY | SL-ZDO | EA | R26-1483 | 3.2 | 3.2 | 7.1 | 1.28 |   |
| D01 | 2026-11-30 09:25:56 | BY | SR-ANT | EA | R26-1673 | 4.0 | 16.9 | 3.0 | 1.1 |   |
| D01 | 2026-11-30 09:30:04 | BY | LV-110 | EA | L26-1734 | 13.9 | 3.5 | 4.5 | 1.91 |   |
| D01 | 2026-11-30 09:32:52 | BY | SL-7P | CS | R26-1612 | 13.4 | 19.8 | 7.7 | 30.82 |   |
| D01 | 2026-11-30 09:39:09 | BY | SR-BRS | EA | R26-1743 | 5.9 | 3.9 | 1.5 | 0.19 |   |
| D01 | 2026-11-30 09:44:52 | BY | BP-72H | EA | R26-1823 | 4.5 | 2.9 | 6.0 | 0.75 |   |
| D01 | 2026-11-30 09:48:27 | BY | BP-36AA | CS | R26-1895 | 18.0 | 13.1 | 3.1 | 5.33 |   |
| D01 | 2026-11-30 09:53:20 | BY | KT-312 | EA | L26-1754 | 18.0 | 14.0 | 9.0 | 8.14 |   |
| D01 | 2026-11-30 09:57:48 | BY | BP-A4D | CS | R26-1762 | 14.6 | 12.6 | 8.6 | 12.46 |   |
| D01 | 2026-11-30 10:03:31 | BY | BP-2560 | EA | R26-1691 | 13.9 | 10.0 | 7.0 | 9.37 |   |
| D01 | 2026-11-30 10:08:53 | BY | LV-320 | EA | L26-1947 | 4.1 | 7.0 | 12.0 | 3.09 |   |
| D01 | 2026-11-30 10:12:53 | BY | CALBLK-12 | CAL |   | 12.0 | 12.0 | 12.0 | 9.99 |   |
| D02 | 2026-12-01 08:05:28 | BY | CALBLK-12 | CAL |   | 12.0 | 12.0 | 12.0 | 10.0 |   |
| D02 | 2026-12-01 08:11:40 | BY | SR-SCH | CS | L26-1464 | 18.6 | 16.7 | 9.7 | 23.17 |   |
| D02 | 2026-12-01 08:16:35 | BY | SR-HNG | CS | L26-1381 | 16.5 | 14.6 | 9.6 | 22.12 |   |
| D02 | 2026-12-01 08:21:08 | BY | SR-CH7 | EA | R26-1903 | 7.0 | 4.9 | 3.0 | 1.11 |   |
| D02 | 2026-12-01 08:22:18 | BY | SR-CH7 | EA | R26-1903 | 3.0 | 4.9 | 6.9 | 1.1 | rescan |
| D02 | 2026-12-01 08:27:28 | BY | SR-HNG | EA | L26-1381 | 3.9 | 7.0 | 2.9 | 0.87 |   |
| D02 | 2026-12-01 08:31:52 | BY | EN-1008 | CS | R26-1606 | 14.8 | 10.6 | 21.0 | 20.52 |   |
| D02 | 2026-12-01 08:38:26 | BY | SP-030 | CS | R26-1458 | 27.6 | 26.8 | 12.7 | 42.5 |   |
| D02 | 2026-12-01 08:39:36 | BY | SP-030 | CS | R26-1458 | 26.8 | 27.7 | 12.6 | 42.74 | rescan |
| D02 | 2026-12-01 08:46:20 | BY | TR-30 | CS | R26-1390 | 12.5 | 9.5 | 16.6 | 43.38 |   |
| D02 | 2026-12-01 08:53:01 | BY | BP-36D | CS | R26-1837 | 12.6 | 18.6 | 4.5 | 9.18 |   |
| D02 | 2026-12-01 08:57:43 | BY | RG-HTR | EA | L26-1770 | 5.0 | 8.0 | 11.0 | 3.31 |   |
| D02 | 2026-12-01 08:58:53 | BY | RG-HTR | EA | L26-1770 | 11.0 | 8.0 | 4.9 | 3.31 | rescan |
| D02 | 2026-12-01 09:05:24 | BY | CB-300N | CS | L26-1826 | 16.5 | 16.6 | 16.6 | 38.23 |   |
| D02 | 2026-12-01 09:11:54 | BY | SP-020 | CS | R26-1438 | 17.6 | 23.7 | 12.6 | 31.72 |   |
| D02 | 2026-12-01 09:14:25 | BY | RG-20L | CS | L26-1451 | 21.5 | 14.6 | 12.6 | 21.46 |   |
| D02 | 2026-12-01 09:19:52 | BY | CB-500N | EA | L26-1398 | 5.4 | 18.0 | 18.0 | 15.25 |   |
| D02 | 2026-12-01 09:24:01 | BY | SR-STB | EA | L26-1682 | 9.0 | 3.1 | 4.0 | 0.92 |   |
| D02 | 2026-12-01 09:27:56 | BY | EN-1614 | EA | R26-1654 | 14.0 | 16.1 | 10.3 | 15.69 |   |
| D02 | 2026-12-01 09:34:04 | BY | TR-BRK | EA | L26-1581 | 26.0 | 6.0 | 4.0 | 5.08 |   |
| D02 | 2026-12-01 09:35:14 | BY | TR-BRK | EA | L26-1581 | 6.1 | 4.1 | 26.1 | 5.11 | rescan |
| D02 | 2026-12-01 09:38:16 | BY | SR-CHG | CS | R26-1618 | 16.7 | 12.6 | 8.6 | 16.17 |   |
| D02 | 2026-12-01 09:41:32 | BY | SL-7Q | CS | R26-1964 | 12.0 | 8.2 | 9.2 | 15.43 |   |
| D02 | 2026-12-01 09:48:20 | BY | SR-WPR | EA | L26-1415 | 18.6 | 16.5 | 8.6 | 17.2 |   |
| D02 | 2026-12-01 09:51:09 | BY | KT-602 | EA | L26-1485 | 18.0 | 12.0 | 28.1 | 28.89 |   |
| D02 | 2026-12-01 09:56:59 | BY | TR-GND | EA | R26-1410 | 3.0 | 3.9 | 50.0 | 8.65 |   |
| D02 | 2026-12-01 09:59:50 | BY | SW-30 | CS | R26-1782 | 17.6 | 14.6 | 5.6 | 64.64 |   |
| D02 | 2026-12-01 10:04:13 | BY | SR-ORS | EA | R26-1709 | 1.5 | 4.1 | 6.0 | 0.23 |   |
| D02 | 2026-12-01 10:09:21 | BY | CB-100 | CS | L26-1736 | 12.6 | 12.6 | 12.7 | 15.62 |   |
| D02 | 2026-12-01 10:14:56 | BY | TR-35 | EA | R26-1520 | 10.0 | 13.0 | 4.0 | 11.85 |   |
| D02 | 2026-12-01 10:16:06 | BY | TR-35 | EA | R26-1520 | 12.9 | 10.0 | 4.1 | 11.92 | rescan |
| D02 | 2026-12-01 10:20:06 | BY | CALBLK-12 | CAL |   | 12.0 | 12.0 | 12.1 | 10.01 |   |

… (212 more rows in the original file)

## erp\_bom\_export\_20261207.csv

[Open the file](inputs/erp_bom_export_20261207.csv) · CSV table, 20 KB

| parent\_item | component | component\_descr | qty\_per | use\_code | eff\_from | eff\_to |
|---|---|---|---|---|---|---|
| ASM-2207 | BP-36AA | Cell, 3.6 V AA, replacement | 1 | I | 2026-04-06 |   |
| ASM-2207 | PCB-1151 | Recorder board | 1 | I | 2026-04-06 |   |
| ASM-2311 | BP-1441 | Pack, satellite telemetry 14.4 V | 1 | I | 2023-01-02 | 2026-08-16 |
| ASM-2311 | BP-1442 | Pack, satellite telemetry 14.4 V, hi-cap | 1 | I | 2026-08-17 |   |
| ASM-2311 | HSG-3377 | Power tray bracket | 1 | I | 2023-01-02 |   |
| ASM-2311 | PCB-1144 | Charge controller board | 1 | I | 2023-01-02 |   |
| CB-050 | CON-0412 | Connector, wet-mate | 1 | I | 2023-01-02 |   |
| CB-050 | CTN-0207 | Carton, coil | 1 | I | 2023-01-02 |   |
| CB-050 | LBL-0105 | Label, part | 1 | I | 2023-01-02 |   |
| CB-050 | WIR-0881 | Cable stock, per ft | 50 | I | 2023-01-02 |   |
| CB-050N | CON-0412 | Connector, wet-mate | 1 | I | 2023-01-02 |   |
| CB-050N | CTN-0207 | Carton, coil | 1 | I | 2023-01-02 |   |
| CB-050N | LBL-0105 | Label, part | 1 | I | 2023-01-02 |   |
| CB-050N | WIR-0881 | Cable stock, per ft | 50 | I | 2023-01-02 |   |
| CB-100 | CON-0412 | Connector, wet-mate | 1 | I | 2023-01-02 |   |
| CB-100 | CTN-0207 | Carton, coil | 1 | I | 2023-01-02 |   |
| CB-100 | LBL-0105 | Label, part | 1 | I | 2023-01-02 |   |
| CB-100 | WIR-0881 | Cable stock, per ft | 100 | I | 2023-01-02 |   |
| CB-100N | CON-0412 | Connector, wet-mate | 1 | I | 2023-01-02 |   |
| CB-100N | CTN-0207 | Carton, coil | 1 | I | 2023-01-02 |   |
| CB-100N | LBL-0105 | Label, part | 1 | I | 2023-01-02 |   |
| CB-100N | WIR-0881 | Cable stock, per ft | 100 | I | 2023-01-02 |   |
| CB-150 | CON-0412 | Connector, wet-mate | 1 | I | 2023-01-02 |   |
| CB-150 | CTN-0207 | Carton, coil | 1 | I | 2023-01-02 |   |
| CB-150 | LBL-0105 | Label, part | 1 | I | 2023-01-02 |   |
| CB-150 | WIR-0881 | Cable stock, per ft | 150 | I | 2023-01-02 |   |
| CB-150N | CON-0412 | Connector, wet-mate | 1 | I | 2023-01-02 |   |
| CB-150N | CTN-0207 | Carton, coil | 1 | I | 2023-01-02 |   |
| CB-150N | LBL-0105 | Label, part | 1 | I | 2023-01-02 |   |
| CB-150N | WIR-0881 | Cable stock, per ft | 150 | I | 2023-01-02 |   |
| CB-200 | CON-0412 | Connector, wet-mate | 1 | I | 2023-01-02 |   |
| CB-200 | CTN-0207 | Carton, coil | 1 | I | 2023-01-02 |   |
| CB-200 | LBL-0105 | Label, part | 1 | I | 2023-01-02 |   |
| CB-200 | WIR-0881 | Cable stock, per ft | 200 | I | 2023-01-02 |   |
| CB-200N | CON-0412 | Connector, wet-mate | 1 | I | 2023-01-02 |   |
| CB-200N | CTN-0207 | Carton, coil | 1 | I | 2023-01-02 |   |
| CB-200N | LBL-0105 | Label, part | 1 | I | 2023-01-02 |   |
| CB-200N | WIR-0881 | Cable stock, per ft | 200 | I | 2023-01-02 |   |
| CB-300 | CON-0412 | Connector, wet-mate | 1 | I | 2023-01-02 |   |
| CB-300 | CTN-0207 | Carton, coil | 1 | I | 2023-01-02 |   |
| CB-300 | LBL-0105 | Label, part | 1 | I | 2023-01-02 |   |
| CB-300 | WIR-0881 | Cable stock, per ft | 300 | I | 2023-01-02 |   |
| CB-300N | CON-0412 | Connector, wet-mate | 1 | I | 2023-01-02 |   |
| CB-300N | CTN-0207 | Carton, coil | 1 | I | 2023-01-02 |   |
| CB-300N | LBL-0105 | Label, part | 1 | I | 2023-01-02 |   |
| CB-300N | WIR-0881 | Cable stock, per ft | 300 | I | 2023-01-02 |   |
| CB-500 | CON-0412 | Connector, wet-mate | 1 | I | 2023-01-02 |   |
| CB-500 | CTN-0207 | Carton, coil | 1 | I | 2023-01-02 |   |
| CB-500 | LBL-0105 | Label, part | 1 | I | 2023-01-02 |   |
| CB-500 | WIR-0881 | Cable stock, per ft | 500 | I | 2023-01-02 |   |
| CB-500N | CON-0412 | Connector, wet-mate | 1 | I | 2023-01-02 |   |
| CB-500N | CTN-0207 | Carton, coil | 1 | I | 2023-01-02 |   |
| CB-500N | LBL-0105 | Label, part | 1 | I | 2023-01-02 |   |
| CB-500N | WIR-0881 | Cable stock, per ft | 500 | I | 2023-01-02 |   |
| CB-EXT | CON-0412 | Connector, wet-mate | 1 | I | 2023-01-02 |   |
| CB-EXT | CTN-0207 | Carton, coil | 1 | I | 2023-01-02 |   |
| CB-EXT | LBL-0105 | Label, part | 1 | I | 2023-01-02 |   |
| CB-EXT | WIR-0881 | Cable stock, per ft | 25 | I | 2023-01-02 |   |
| EN-1008P | BRK-0118 | Pole bracket pair | 1 | I | 2023-01-02 |   |

… (326 more rows in the original file)

## erp\_lot\_log\_20261207.csv

[Open the file](inputs/erp_lot_log_20261207.csv) · CSV table, 30 KB

| lot | item\_no | close\_date | pack\_spec | qty\_packed\_ea | shipped\_ea | issued\_other\_ea | on\_hand\_ea |
|---|---|---|---|---|---|---|---|
| R25-1482 | EN-2420 | 2025-11-03 | VENDOR STD | 12 | 8 | 2 | 2 |
| L25-1485 | KT-402 | 2025-11-03 | PS-KT402-A | 7 | 4 | 1 | 2 |
| R25-1489 | SL-10P | 2025-11-04 | PS-SL10P-A | 108 | 98 | 5 | 5 |
| L25-1490 | SR-WPR | 2025-11-04 | PS-SRWPR-A | 301 | 301 | 0 | 0 |
| L25-1494 | TL-420 | 2025-11-04 | PS-TL420-A | 39 | 38 | 1 | 0 |
| L25-1497 | KT-601 | 2025-11-05 | PS-KT601-A | 8 | 6 | 2 | 0 |
| R25-1502 | SL-C1Q | 2025-11-05 | PS-SLC1Q-A | 627 | 624 | 3 | 0 |
| L25-1504 | SR-HNG | 2025-11-05 | PS-SRHNG-A | 51 | 48 | 3 | 0 |
| R25-1506 | SR-ORS | 2025-11-05 | VENDOR STD | 43 | 38 | 5 | 0 |
| L25-1512 | TL-310 | 2025-11-05 | PS-TL310-A | 15 | 15 | 0 | 0 |
| L25-1519 | CB-050N | 2025-11-06 | PS-CB050N-A | 22 | 17 | 5 | 0 |
| L25-1524 | CB-300 | 2025-11-06 | PS-CB300-A | 11 | 11 | 0 | 0 |
| L25-1526 | LV-130 | 2025-11-06 | PS-LV130-A | 21 | 18 | 3 | 0 |
| L25-1533 | EN-2016P | 2025-11-07 | PS-EN2016P-A | 16 | 4 | 2 | 10 |
| R25-1537 | BP-37H | 2025-11-10 | VENDOR STD | 54 | 48 | 6 | 0 |
| L25-1544 | FL-VEL | 2025-11-10 | PS-FLVEL-A | 5 | 5 | 0 | 0 |
| L25-1545 | KT-920 | 2025-11-10 | PS-KT920-A | 4 | 3 | 1 | 0 |
| R25-1551 | SL-4P | 2025-11-10 | PS-SL4P-A | 14 | 5 | 5 | 4 |
| R25-1554 | SL-4Q | 2025-11-10 | PS-SL4Q-A | 38 | 37 | 1 | 0 |
| R25-1559 | SR-CHG | 2025-11-10 | VENDOR STD | 391 | 386 | 5 | 0 |
| L25-1565 | SR-STB | 2025-11-10 | PS-SRSTB-A | 5 | 4 | 1 | 0 |
| R25-1570 | SW-50 | 2025-11-10 | VENDOR STD | 65 | 65 | 0 | 0 |
| L25-1572 | TL-410 | 2025-11-10 | PS-TL410-A | 13 | 2 | 0 | 11 |
| L25-1579 | CB-050 | 2025-11-11 | PS-CB050-A | 258 | 249 | 5 | 4 |
| L25-1585 | CB-150N | 2025-11-11 | PS-CB150N-A | 4 | 2 | 2 | 0 |
| L25-1589 | EN-1210P | 2025-11-11 | PS-EN1210P-A | 68 | 59 | 5 | 4 |
| R25-1593 | EN-2016 | 2025-11-11 | VENDOR STD | 14 | 9 | 5 | 0 |
| L25-1597 | KT-910 | 2025-11-11 | PS-KT910-A | 14 | 4 | 0 | 10 |
| L25-1603 | LV-110 | 2025-11-11 | PS-LV110-A | 21 | 16 | 5 | 0 |
| L25-1607 | LV-140 | 2025-11-11 | PS-LV140-A | 233 | 233 | 0 | 0 |
| L25-1608 | RG-20 | 2025-11-11 | PS-RG20-A | 46 | 46 | 0 | 0 |
| R25-1610 | SL-7P | 2025-11-11 | PS-SL7P-A | 3 | 2 | 1 | 0 |
| L25-1612 | TL-200 | 2025-11-11 | PS-TL200-A | 71 | 55 | 5 | 11 |
| L25-1613 | TL-400 | 2025-11-11 | PS-TL400-A | 4 | 3 | 1 | 0 |
| R25-1618 | TR-20 | 2025-11-11 | VENDOR STD | 9 | 6 | 3 | 0 |
| L25-1620 | CB-300N | 2025-11-12 | PS-CB300N-A | 13 | 11 | 2 | 0 |
| L25-1624 | KT-RG1 | 2025-11-12 | PS-KTRG1-A | 7 | 7 | 0 | 0 |
| L25-1628 | RG-20L | 2025-11-12 | PS-RG20L-A | 6 | 5 | 1 | 0 |
| L25-1629 | RG-30L | 2025-11-12 | PS-RG30L-A | 4 | 4 | 0 | 0 |
| L25-1630 | SR-CA4 | 2025-11-12 | PS-SRCA4-A | 3 | 1 | 2 | 0 |
| R25-1635 | EN-1412 | 2025-11-13 | VENDOR STD | 5 | 2 | 3 | 0 |
| L25-1637 | RG-HTR | 2025-11-13 | PS-RGHTR-A | 3 | 1 | 2 | 0 |
| R25-1642 | SL-T10 | 2025-11-13 | PS-SLT10-A | 1011 | 1009 | 2 | 0 |
| R25-1649 | SP-060 | 2025-11-13 | VENDOR STD | 4 | 2 | 2 | 0 |
| L25-1654 | KT-103 | 2025-11-14 | PS-KT103-A | 7 | 7 | 0 | 0 |
| R25-1661 | SW-100 | 2025-11-14 | VENDOR STD | 7 | 2 | 5 | 0 |
| R25-1664 | SW-30 | 2025-11-14 | VENDOR STD | 125 | 122 | 3 | 0 |
| R25-1669 | EN-1008 | 2025-11-17 | VENDOR STD | 14 | 14 | 0 | 0 |
| L25-1674 | RG-30 | 2025-11-17 | PS-RG30-A | 8 | 6 | 2 | 0 |
| R25-1679 | SL-C1P | 2025-11-17 | PS-SLC1P-A | 41 | 27 | 5 | 9 |
| R25-1684 | SR-ORK | 2025-11-17 | VENDOR STD | 8 | 2 | 0 | 6 |
| L25-1690 | TL-500 | 2025-11-17 | PS-TL500-A | 20 | 17 | 3 | 0 |
| R25-1692 | BP-1441 | 2025-11-18 | VENDOR STD | 39 | 1 | 38 | 0 |
| R25-1694 | SL-T100 | 2025-11-18 | PS-SLT100-A | 1012 | 1012 | 0 | 0 |
| L25-1697 | SN-620 | 2025-11-18 | PS-SN620-A | 5 | 2 | 3 | 0 |
| R25-1701 | SR-BRS | 2025-11-18 | VENDOR STD | 6 | 5 | 1 | 0 |
| L25-1707 | SR-SCT | 2025-11-18 | PS-SRSCT-A | 100 | 97 | 3 | 0 |
| L25-1709 | SR-SPH | 2025-11-18 | PS-SRSPH-A | 54 | 49 | 5 | 0 |
| L25-1710 | KT-401 | 2025-11-19 | PS-KT401-A | 21 | 5 | 5 | 11 |

… (562 more rows in the original file)
