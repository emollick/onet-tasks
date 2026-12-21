# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Building\_Rules\_Nathan\_Thomas.eml

[Open the file](inputs/Building_Rules_Nathan_Thomas.eml) · email, 2 KB

```
From: Nathan Thomas <nathan.thomas@tiberbuildingdc.com>
To: Janet Romero <janet.romero@swampoodletransmission.com>, Reggie Reid <reggie.reid@swampoodletransmission.com>
Date: Wed, 30 Sep 2026 10:14:22 -0400
Subject: Roof and penthouse work, October and November

Janet, Reggie,

Here is everything for the fall so you have it in one place.

1. You have the roof on two weekends: October 17 and 18, and October 24 and 25, 7 am to 6 pm. From Monday, October 26 through Friday, November 6 nobody works on the roof or in the penthouse. That comes from the Capitol Police and I can't bend it. You can still operate your positions.

2. The loading dock takes deliveries Monday to Thursday, 7 to 3. Nothing on Fridays or weekends. The dock is closed Monday, October 12. If you want it for a weekend, it has to be here by the Thursday before.

3. The space above the ceilings on the penthouse level is return air for AHU-2. The fire inspector walked it in August and wrote up two tenants, so I will be looking at cable jackets before you close any tile.

4. New cable in the riser shaft is a permit and the building's own contractor. Figure 20 business days once I have drawings.

5. Nothing is fastened to the membrane or the parapet. Tray and conduit sit on rubber blocks, 5 ft apart at most, with a block at each end of the run.

6. Any sleeve you open gets firestopped again the same day, with a listed product.

7. Metal cable coming in from the roof gets a surge protector where it enters, spares too, bonded to the closet ground bar.

8. No lithium batteries over 100 Wh in the penthouse or on the roof. That one is our insurer.

9. Generator transfer test is the first Tuesday of the month at 6 pm, as always. House panels on the roof and the penthouse circuits drop for up to 90 seconds. I can move a test if I have a week's notice.

Nathan Thomas
Chief Engineer, The Tiber Building
202-555-0131
```

## Norrsken\_Position\_6\_Addendum.pdf

[Open the file](inputs/Norrsken_Position_6_Addendum.pdf) · PDF, 64 KB

```
ADDENDUM 2 TO LIVE POSITION AGREEMENT SLA-2025-11
Position 6, Tiber Building roof
Between Swampoodle Transmission LLC (Swampoodle) and Norrsken Television AB, Washington Bureau
(Norrsken). Effective September 30, 2026.
1. Use
Norrsken has sole use of Position 6 from October 30, 2026 to January 31, 2027. Rehearsal from the position
is Wednesday, October 28.
2. Technical minimum
2.1 The roof network connects to the Hub over two optical paths of at least 10 Gb/s each, in separate cable
sheaths. With either path down, every position stays on air.
2.2 No single network switch failure takes more than three positions off air.
2.3 Position 6 has at least 1 Gb/s to the Hub.
2.4 All network equipment between the Position 6 box and the Hub, the box included, rides through a
10-minute loss of building power at full rated load.
2.5 Copper links are certified to Category 6A as permanent links, and fiber is loss tested. Swampoodle
sends the result files by noon on October 28. Instruments must have been calibrated within the 12
months before the test.
3. Equipment paid for by Norrsken
3.1 Norrsken repays Swampoodle at invoice cost for equipment and material installed for the sole use of
Position 6, up to $3,200.00 in total before tax.
3.2 Shared equipment, spares, tools, test instruments and shipping are Swampoodle's cost.
3.3 Any amount over $3,200.00 needs written approval from Norrsken before the order is placed. Without
it, the excess is Swampoodle's cost.
3.4 Position 6 items go on their own requisition and invoice. Norrsken owns them when it has paid.
4. Contact
Isabella Tucker, Bureau Operations Manager, isabella.tucker@norrskentv-dc.com, 202-555-0178.
For Swampoodle
Janet Romero
Janet Romero, General Manager
September 30, 2026
For Norrsken
Isabella Tucker
Isabella Tucker, Bureau Operations Manager
September 30, 2026
```

## Product\_Data\_Extracts.pdf

[Open the file](inputs/Product_Data_Extracts.pdf) · PDF, 48 KB

```
--- page 1 of 3 ---
Roof Refresh: pages pulled from manufacturer data sheets
1
Corvane CX access switches
CX48-UB
CX48-P
CX24-UB
CX24-P
1G copper ports
48
48
24
24
PoE per port
802.3bt Type 3, 60 W
802.3at, 30 W
802.3bt Type 3, 60 W
802.3at, 30 W
PoE available, one supply
760 W
740 W
435 W
435 W
SFP+ slots (1G or 10G)
4
4
2
2
Own draw, no PoE
120 W
105 W
85 W
70 W
Supply efficiency
91%
91%
91%
91%
Height, depth
1U, 17.5 in.
1U, 17.5 in.
1U, 16.1 in.
1U, 16.1 in.
Supply inlet
IEC 60320 C16
IEC 60320 C14
IEC 60320 C16
IEC 60320 C14
Operating
0 to 45 C
0 to 45 C
0 to 45 C
0 to 45 C
• PoE is reserved by class when a device connects: Class 3, 15.4 W. Class 4, 30 W. Class 6, 60 W. A port is refused when the reserve
would pass the PoE available.
• Rack ears are in the box. Power cord and stacking cables are not.
• Stacking: two ports at the rear of each switch. Stacked switches run as one unit and may share uplinks. Two switches are closed into a
ring with two cables.
• Software: switches ship with the Base image. Stacking, 10G on the SFP+ slots and IGMP querier need the Edge Plus license, one per
switch. Without it these features stop 30 days after first boot.
Optics matrix
Optic
CX48-UB
CX48-P
CX24-UB
CX-7024F ports 17 to 24
HX8 slots
SFP-10G-SR
Yes
Yes
Yes
Yes
No
SFP-10G-LRM
Yes
No
Yes
Yes
No
SFP-10G-LR
Yes
Yes
Yes
Yes
No
SFP-10G-BX-U / -D
Yes
Yes
Yes
Yes
No
SFP-1G-SX, SFP-1G-LX
Yes
Yes
Yes
Yes
Yes
SFP-1G-LX-I
Yes
Yes
Yes
Yes
Yes
Reach is as set by IEEE 802.3 for the fiber installed.

--- page 2 of 3 ---
Roof Refresh: pages pulled from manufacturer data sheets
2
Corvane HX hardened line
HX8-BT
HX8-P
Copper ports
4 x 802.3bt 60 W, 4 x PoE+ 30 W
8 x PoE+ 30 W
PoE total at 54 VDC
200 W
200 W
SFP slots
2 x 1000BASE-X
2 x 1000BASE-X
Own draw
11 W
10 W
Operating
-40 to 70 C
-40 to 70 C
DIN width
2.6 in.
2.6 in.
Part
What it does
DIN width
HX-PS240
120 VAC to 54 VDC, 240 W. Screw terminals for AC.
2.5 in.
HX-UPS54
Sits between HX-PS240 and the load. Needs at least one HX-BAT. Will not run without
HX-PS240.
2.4 in.
HX-BAT
AGM battery module. One module: 22 min at 60 W, 12 min at 120 W, 7 min at 180 W.
7.3 in.
Optics in an outdoor enclosure must carry the same temperature rating as the switch.
Garrick RM line-interactive UPS
U1500RM
U1500RM + U1500-XB
U2200RM
U2200RM-LI
U3000RM
Rating
1500 VA / 1350 W
1500 VA / 1350 W
2200 VA / 1980 W
2200 VA / 1980 W
3000 VA / 2700 W
Height
2U
4U
2U
2U
2U
Depth
19 in.
19 in.
24 in.
20 in.
26 in.
Input plug
NEMA 5-15P
NEMA 5-15P
NEMA 5-20P
NEMA 5-20P
NEMA L5-30P
Outlets
6 x 5-15R
6 x 5-15R
8 x 5-15/20R
8 x 5-15/20R
8 x 5-15/20R
Battery
Lead-acid
Lead-acid
Lead-acid
Li-ion, 620 Wh
Lead-acid
Min. at 600 W
14
45
28
40
41
Min. at 800 W
9
31
19
29
29
Min. at 1000 W
6
22
14
22
22
Min. at 1200 W
4
16
10
17
17
Network card U-NIC is optional on all models. Rail kit is in the box.

--- page 3 of 3 ---
Roof Refresh: pages pulled from manufacturer data sheets
3
Powered devices
Device
PoE standard
Class
Max draw
Typical
Network ports
Calder CV-30 PTZ camera
802.3bt Type 3
6
48 W, heater on below 41 F
22 W
1
Brightwater EN-2 encoder/decoder
802.3at
4
22 W
16 W
2 (PoE on A)
Telos-Park TP-4 panel
802.3af
3
11 W
8 W
1
Roof access point RW-6E
802.3at
4
23 W
14 W
1
The CV-30 stays dark on a lower-class port. It has no DC input.
Fairlawn SPB surge protectors
SPB-12
SPB-12BT
Ports
12
12
Category
6A, shielded
6A, shielded
PoE passed
802.3at, 30 W per port
802.3bt Type 4, 90 W per port
Cable side / equipment side
IDC punch-down / RJ45 jack
IDC punch-down / RJ45 jack
Ground
#6 lug, lug in box
#6 lug, lug in box
Halden CT-600 copper certifier
Category 6A to 500 MHz. Channel adapters ship with the unit. Permanent link and modular plug adapters are separate sets.
Calibration interval 12 months.
```

## Purchasing\_and\_Stock\_2026.xlsx

[Open the file](inputs/Purchasing_and_Stock_2026.xlsx) · Excel workbook, 14 KB

**Sheet: Rules**

| Purchasing at Swampoodle |   |
|---|---|
| Angela Perez, updated January 6, 2026 |   |
| 1 | Fill in one PR form per vendor. If a customer is paying, that customer's items go on a separate form, even when the vendor is the same. |
| 2 | Take the next number from the PR Log. Put the vendor's quote number and the vendor's part number on every form. |
| 3 | Show prices before tax. I add tax when I write the PO. Freight goes on its own line. |
| 4 | Check the Stock tab and the open orders in the log first. Do not ask for what we have. |
| 5 | Up to \$1,000, the requester signs. Up to \$10,000, Janet signs. Over \$10,000, Janet and Yasmin Hernandez both sign, and the form shows a second written quote or the reason there is only one source. |
| 6 | The \$10,000 is counted per vendor per project. Add up all the forms to that vendor, including customer-paid ones. Orders are not divided to stay under it. |
| 7 | Every line gets a GL code: 1290 customer-paid, to be rebilled. 1510 equipment and material installed on a project. 6220 software and licenses. 6240 rentals and calibration. 6310 repair parts. 6320 tools, consumables and spares. |
| 8 | Give the date the goods must be on the dock, and say what each line is for in words I can read. If the line replaces something on an approved list, say what. |
| 9 | I send POs the morning after the last signature. |

**Sheet: PR Form**

| Swampoodle Transmission LLC |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| PURCHASE REQUISITION |   |   |   |   |   |   |   |   |   |
| PR number |   |   |   |   | Date |   |   |   |   |
| Requested by |   |   |   |   | Project |   |   |   |   |
| Vendor |   |   |   |   | Vendor contact |   |   |   |   |
| Quote number |   |   |   |   | Quote date |   |   |   |   |
| Paid by |   |   |   |   | On dock by |   |   |   |   |
| Deliver to |   |   |   |   | Vendor total, this project |   |   |   |   |
| Line | Vendor part number | Description | Qty | Unit | Unit price | Extended | GL code | On dock by | What it is for |
| 1 |   |   |   |   |   |   |   |   |   |
| 2 |   |   |   |   |   |   |   |   |   |
| 3 |   |   |   |   |   |   |   |   |   |
| 4 |   |   |   |   |   |   |   |   |   |
| 5 |   |   |   |   |   |   |   |   |   |
| 6 |   |   |   |   |   |   |   |   |   |
| 7 |   |   |   |   |   |   |   |   |   |
| 8 |   |   |   |   |   |   |   |   |   |
| 9 |   |   |   |   |   |   |   |   |   |
| 10 |   |   |   |   |   |   |   |   |   |
| 11 |   |   |   |   |   |   |   |   |   |
| 12 |   |   |   |   |   |   |   |   |   |
| 13 |   |   |   |   |   |   |   |   |   |
| 14 |   |   |   |   |   |   |   |   |   |
| 15 |   |   |   |   |   |   |   |   |   |
| 16 |   |   |   |   |   |   |   |   |   |
| 17 |   |   |   |   |   |   |   |   |   |
| 18 |   |   |   |   |   |   |   |   |   |
| 19 |   |   |   |   |   |   |   |   |   |
| 20 |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   | Subtotal | 0 |   |   |   |
|   |   |   |   |   | Freight |   |   |   |   |
|   |   |   |   |   | Total before tax | 0 |   |   |   |
| Second quote, or why one source |   |   |   |   |   |   |   |   |   |
| Instructions to vendor |   |   |   |   |   |   |   |   |   |
| Requested by / date |   |   |   |   |   |   |   |   |   |
| Janet Romero / date |   |   |   |   |   |   |   |   |   |
| Yasmin Hernandez / date (over \$10,000) |   |   |   |   |   |   |   |   |   |

**Sheet: PR Log**

| PR Log 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| PR number | Date | Requested by | Vendor | What | Total before tax | PO | Status | Due |
| PR-26-038 | 2026-06-09 | J. Long | Calder Camera Direct | 6 CV-30 PTZ cameras, wall mounts included | 17700 | PO-26-031 | Received 09/11 |   |
| PR-26-039 | 2026-06-09 | J. Long | Brightwater Video | 6 EN-2 encoder/decoders | 14880 | PO-26-032 | Open, partial: 4 received 09/18 | 10/14/2026 (2) |
| PR-26-040 | 2026-06-09 | J. Long | Telos-Park Systems | 6 TP-4 intercom/IFB panels | 5340 | PO-26-033 | Received 08/27 |   |
| PR-26-041 | 2026-06-16 | A. Perez | District Office Supply | Toner, paper | 212.4 | PO-26-034 | Received 06/18 |   |
| PR-26-042 | 2026-06-24 | R. Reid | Fairlawn Cable &amp; Connector | Coax connectors, strip blades | 318.5 | PO-26-035 | Received 06/25 |   |
| PR-26-043 | 2026-07-02 | R. Reid | Anacostia Electric | Receptacles at P5 and P6 | 2650 | PO-26-036 | Done 09/22 |   |
| PR-26-044 | 2026-07-08 | J. Romero | Capitol Rigging | Davit inspection | 875 | PO-26-037 | Done 07/21 |   |
| PR-26-045 | 2026-07-14 | R. Reid | Chesapeake Datacom Supply | 2 SFP-10G-BX-U, Hub spares project, cancelled after receipt | 396 | PO-26-038 | Received 07/20 |   |
| PR-26-046 | 2026-07-20 | A. Perez | District Office Supply | Chairs | 640 | PO-26-039 | Received 07/29 |   |
| PR-26-047 | 2026-07-28 | R. Reid | Fairlawn Cable &amp; Connector | Device cords, 10 ea DC-6A-6X | 230 | PO-26-040 | Received 07/29 |   |
| PR-26-048 | 2026-08-04 | R. Reid | Hub HVAC Services | Suite 310 filter change | 390 | PO-26-041 | Done 08/11 |   |
| PR-26-049 | 2026-08-11 | J. Romero | Garrick Power | Hub plant UPS batteries | 3120 | PO-26-042 | Received 08/24 |   |
| PR-26-050 | 2026-08-18 | R. Reid | Tidewater Test &amp; Rental | OTDR rental, 3 days | 240 | PO-26-043 | Closed |   |
| PR-26-051 | 2026-08-25 | R. Reid | Chesapeake Datacom Supply | 2 RW-6E roof access points with mounts | 1480 | PO-26-044 | Open, shipping | 10/13/2026 |
| PR-26-052 | 2026-09-01 | A. Perez | District Office Supply | Toner | 164.2 | PO-26-045 | Received 09/03 |   |
| PR-26-053 | 2026-09-08 | R. Reid | Fairlawn Cable &amp; Connector | Ground wire, lugs, strut | 221.75 | PO-26-046 | Received 09/09 |   |
| PR-26-054 | 2026-09-10 | J. Romero | Capitol Rigging | Posts at P5 and P6 | 1940 | PO-26-047 | Done 09/21 |   |
| PR-26-055 | 2026-09-16 | R. Reid | Blue Ridge Satcom Parts | Spare LNB, 3.7 to 4.2 | 318 | PO-26-048 | Received 09/21 |   |
| PR-26-056 | 2026-09-23 | A. Perez | District Office Supply | Folding tables | 288 | PO-26-049 | Received 09/25 |   |
| PR-26-057 | 2026-09-29 | R. Reid | Fairlawn Cable &amp; Connector | Gaffer tape, batteries | 97.6 | PO-26-050 | Received 09/30 |   |

**Sheet: Stock**

| Stock room count |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| R. Reid, September 28, 2026 |   |   |   |   |   |   |
| Bin | Item | Part number | Qty | Unit | Condition | Held for |
| A1 | PTZ camera CV-30 | CV-30 | 6 | EA | New | Roof Refresh |
| A1 | Encoder/decoder EN-2 | EN-2 | 4 | EA | New | Roof Refresh |
| A2 | Intercom/IFB panel TP-4 | TP-4 | 6 | EA | New | Roof Refresh |
| A3 | SDI to fiber converter, old roof |   | 5 | EA | Used, works |   |
| A3 | Coax, RG-6 quad shield, part reel |   | 420 | FT | Good |   |
| A4 | BNC connectors, RG-6 |   | 64 | EA | New |   |
| A4 | F connectors, compression, RG-6 |   | 38 | EA | New |   |
| B1 | Cat6A F/UTP indoor/outdoor CMP, reel tag 1187 | C6A-IOP | 210 | FT | Good, meter marks read |   |
| B1 | Cat6A F/UTP indoor/outdoor CMP, reel tag 1191 | C6A-IOP | 205 | FT | Good, meter marks read |   |
| B1 | Cat6A F/UTP indoor/outdoor CMP, reel tag 1204 | C6A-IOP | 190 | FT | Good, meter marks read |   |
| B1 | Cat6A F/UTP indoor/outdoor CMP, reel tag 1209 | C6A-IOP | 105 | FT | Good, meter marks read |   |
| B2 | Cat6A F/UTP outdoor gel, CMX, full reel | C6A-OSP-1000 | 1000 | FT | New |   |
| B2 | Cat6 U/UTP CMR, blue |   | 640 | FT | Good | Suite 310 |
| B2 | Cat5e, gray |   | 300 | FT | Old |   |
| B3 | Ground wire, #6 green | GW-6 | 60 | FT | New | Roof Refresh |
| B3 | Lugs, #6, two hole |   | 12 | EA | New | Roof Refresh |
| C1 | SFP+ 10GBASE-BX, Tx 1270 / Rx 1330 | SFP-10G-BX-U | 2 | EA | New, sealed |   |
| C1 | SFP 1000BASE-LX | SFP-1G-LX | 1 | EA | New, sealed |   |
| C1 | SFP 1000BASE-SX | SFP-1G-SX | 3 | EA | Pulled, tested |   |
| C2 | Patch cord, duplex SM, LC/UPC to LC/UPC, 3 m | PC-SM-LCLC-D3 | 4 | EA | New |   |
| C2 | Patch cord, duplex OM3, LC/UPC to LC/UPC, 3 m |   | 6 | EA | New |   |
| C2 | Patch cord, simplex SM, SC/APC to SC/APC, 2 m |   | 3 | EA | Used, clean |   |
| C3 | Patch cord, Cat6A shielded, 10 ft | PC-6A-10S | 6 | EA | New |   |
| C3 | Patch cord, Cat6 unshielded, 7 ft |   | 22 | EA | New | Suite 310 |
| C3 | Patch cord, Cat6A shielded, 3 ft | PC-6A-3S | 0 | EA |   |   |
| C4 | Device cord, outdoor, 6 ft | DC-6A-6X | 10 | EA | New | Roof Refresh |
| C4 | Bulkhead jack, Cat6A IP67 | BJ-6A-67 | 8 | EA | New |   |
| C4 | Field plug, Cat6A shielded | FP-6A-5 | 0 | BG |   |   |
| D1 | Power cord, 5-15P to C13 |   | 14 | EA | Used, good |   |
| D1 | Power cord, C13 to C14, 4 ft |   | 9 | EA | Used, good |   |
| D1 | Outdoor pigtail, 14/3 SJTW, 5-15P to bare, 10 ft |   | 4 | EA | New |   |
| D2 | LNB, C-band, 3.7 to 4.2 | NL-3742 | 1 | EA | New, bench tested, good |   |
| D2 | Cold shrink, weatherproofing |   | 9 | EA | New |   |
| D2 | Waveguide gasket, CPR-229 |   | 0 | EA |   |   |
| D3 | UPS 750 VA tower |   | 1 | EA | Batteries dead |   |
| E1 | Copper certifier Halden CT-600, S/N 600-3382 | CT-600 | 1 | EA | Calibration expired 08/14/2026. Channel adapters only |   |
| E1 | Light source and power meter LT-40, S/N LT40-20931 | LT-40 | 1 | EA | Calibration due 02/19/2027 |   |
| E1 | Fiber scope |   | 1 | EA | Good |   |
| E1 | Spectrum analyzer |   | 1 | EA | Good |   |
| E2 | Punch-down tool, IDC |   | 2 | EA | Good |   |
| E2 | Torque wrench, 5/16 in. |   | 1 | EA | Good |   |
| E2 | Fish tape, 100 ft |   | 1 | EA | Good |   |
| E2 | One-click cleaner, SC | FC-CLK-SC | 1 | EA | New |   |
| E2 | One-click cleaner, LC | FC-CLK-LC | 0 | EA | Used up |   |
| E3 | Cable ties, UV black | CTZ-UV | 2 | BG | New |   |
| E3 | Cable labels, UV, book | LB-UV | 0 | BK |   |   |
| E3 | Firestop putty bar | FS-PUT | 0 | EA |   |   |
| E3 | Tray splice kit | WT-SPL | 2 | EA | New |   |
| E3 | Hard hats |   | 5 | EA | Good |   |
| E3 | Harness, full body |   | 3 | EA | Inspected 04/2026 |   |

## Quote\_Blue\_Ridge\_Satcom.eml

[Open the file](inputs/Quote_Blue_Ridge_Satcom.eml) · email, 1 KB

```
From: Blue Ridge Satcom Parts <sales@blueridgesatcomparts.com>
To: Reggie Reid <reggie.reid@swampoodletransmission.com>
Date: Thu, 01 Oct 2026 15:37:08 -0400
Subject: RE: C-band parts for 3.7 m receive, quote BR-5527

Reggie,

Prices on what we stock for a C-band receive feed with a CPR-229G flange. Quote BR-5527, good 30 days.

  Part       Description                                                  Each      Lead time
  NL-3742    LNB, PLL, 3.70 to 4.20 GHz, LO 5150 MHz, N connector         $318.00   3 business days
  NL-3742X   LNB, PLL, external 10 MHz reference, otherwise as above      $465.00   3 business days
  NL-40F     LNB, PLL, with built-in 4.00 to 4.20 GHz filter, LO 5150     $905.00   20 business days
  BRF-42W    Waveguide filter, passband 3.70 to 4.20 GHz, 0.4 dB loss     $540.00   3 business days
  BRF-40N    Waveguide filter, passband 4.00 to 4.20 GHz, 0.5 dB loss,
             45 dB minimum rejection 3.70 to 3.98 GHz                     $685.00   7 business days
  GK-229     Gasket and bolt kit, CPR-229, longer bolts, one joint         $24.00   3 business days

Filters go between the feed and the LNB, which adds a joint. They ship bare, without gasket or bolts. UPS Ground to DC is $32.00 for anything on this list, one box. Lead times include the truck.

Sales desk
Blue Ridge Satcom Parts, Roanoke, Virginia
540-555-0119
```

## Quote\_Chesapeake\_Q-118734.pdf

[Open the file](inputs/Quote_Chesapeake_Q-118734.pdf) · PDF, 45 KB

```
--- page 1 of 2 ---
Chesapeake Datacom Supply, Inc.   Quote Q-118734   Page 1
Beltsville, Maryland
CHESAPEAKE DATACOM SUPPLY
QUOTATION
No. Q-118734
Date: October 1, 2026
Valid to: October 31, 2026
11720 Maryvale Avenue, Beltsville, MD 20705 301-555-0142
To
Swampoodle Transmission LLC
616 North Capitol Street NW, Suite 310
Washington, DC 20001
Your reference
Roof Refresh
Quoted by
Luis Rodriguez, luis.rodriguez@chesdatacomsupply.com
Unit prices as requested. You asked for alternates beside the items on your list, so this covers more than you will need. Order
by part number and quantity.
Part number
Description
Unit
Unit price
Lead time from PO
SWITCHES, LICENSES, ACCESSORIES
CX48-UB
Corvane CX48-UB switch, 48-port 1G 802.3bt Type 3 (60 W), 4x SFP+,
1 PSU
EA
$6,480.00
32 bus. days
CX48-P
Corvane CX48-P switch, 48-port 1G PoE+ (30 W), 4x SFP+, 1 PSU
EA
$3,180.00
Stock, 2 days
CX24-UB
Corvane CX24-UB switch, 24-port 1G 802.3bt Type 3 (60 W), 2x SFP+,
1 PSU
EA
$3,640.00
6 bus. days
CX24-P
Corvane CX24-P switch, 24-port 1G PoE+ (30 W), 2x SFP+, 1 PSU
EA
$1,990.00
Stock, 2 days
CX-EP-1Y
Corvane Edge Plus license, per switch, 1-year term
EA
$265.00
Electronic, 1 day
CX-EP-3Y
Corvane Edge Plus license, per switch, 3-year term
EA
$640.00
Electronic, 1 day
CX-STK-05
Corvane stacking cable, 0.5 m
EA
$118.00
Stock, 2 days
CX-PSU-715
Corvane spare/second power supply, 715 W AC
EA
$410.00
6 bus. days
CORD-515-C13-6
Power cord, NEMA 5-15P to IEC C13, 6 ft
EA
$9.00
Stock, 2 days
CORD-515-C15-6
Power cord, NEMA 5-15P to IEC C15, 6 ft
EA
$14.00
Stock, 2 days
OPTICS (Corvane coded)
SFP-10G-SR
10GBASE-SR SFP+, 850 nm, LC duplex
EA
$84.00
Stock, 2 days
SFP-10G-LRM
10GBASE-LRM SFP+, 1310 nm, LC duplex
EA
$236.00
4 bus. days
SFP-10G-LR
10GBASE-LR SFP+, 1310 nm, LC duplex
EA
$128.00
Stock, 2 days
SFP-10G-BX-U
10GBASE-BX SFP+, 10 km, Tx 1270 / Rx 1330 nm, LC simplex
EA
$198.00
4 bus. days
SFP-10G-BX-D
10GBASE-BX SFP+, 10 km, Tx 1330 / Rx 1270 nm, LC simplex
EA
$198.00
4 bus. days
SFP-1G-SX
1000BASE-SX SFP, 850 nm, LC duplex, 0 to 70 C
EA
$41.00
Stock, 2 days
SFP-1G-LX
1000BASE-LX SFP, 1310 nm, LC duplex, 0 to 70 C
EA
$62.00
Stock, 2 days
SFP-1G-LX-I
1000BASE-LX SFP, 1310 nm, LC duplex, -40 to 85 C
EA
$109.00
4 bus. days
UPS
U1500RM
Garrick U1500RM line-interactive UPS, 1500 VA, 2U
EA
$1,065.00
Stock, 3 days *
U1500-XB
Garrick external battery pack for U1500RM, 2U
EA
$495.00
Stock, 3 days *
U2200RM
Garrick U2200RM line-interactive UPS, 2200 VA, 2U
EA
$1,780.00
5 bus. days *
U2200RM-LI
Garrick U2200RM-LI UPS, 2200 VA, lithium-ion, 2U
EA
$2,420.00
5 bus. days *
U3000RM
Garrick U3000RM line-interactive UPS, 3000 VA, 2U
EA
$2,290.00
5 bus. days *
U-NIC
Garrick network management card, all RM models
EA
$265.00
Stock, 2 days
OUTDOOR / HARDENED
HX8-BT
Corvane HX8-BT hardened switch, 4x 802.3bt 60 W + 4x PoE+, 2x
SFP, DIN
EA
$1,085.00
6 bus. days
HX8-P
Corvane HX8-P hardened switch, 8x PoE+ 30 W, 2x SFP, DIN
EA
$690.00
Stock, 2 days
HX-PS240
DIN power supply, 120 VAC in, 54 VDC 240 W out, -40 to 70 C
EA
$168.00
Stock, 2 days
HX-UPS54
DIN DC-UPS controller, 54 VDC, 240 W
EA
$312.00
5 bus. days

--- page 2 of 2 ---
Chesapeake Datacom Supply, Inc.   Quote Q-118734   Page 2
Beltsville, Maryland
Part number
Description
Unit
Unit price
Lead time from PO
HX-BAT
Battery module for HX-UPS54, sealed AGM, DIN
EA
$146.00
5 bus. days
CABLE
NW6A-IOP-1K
Norwell Cat6A F/UTP indoor/outdoor CMP, 1,000 ft reel
RL
$845.00
15 bus. days
NW6A-CMP-1K
Norwell Cat6A U/UTP CMP, indoor, 1,000 ft reel
RL
$588.00
Stock, 2 days
TEST AND TOOLS
LBL-P300
Label printer, handheld, with case and one cartridge
EA
$389.00
Stock, 2 days
Terms
1. Lead times are business days from receipt of a signed PO and include ground delivery to Washington. We are closed Monday,
October 12.
2. Freight is free on orders over $2,500. Items marked * ship by truck with liftgate: $145.00 per order, any quantity.
3. CX48-UB: factory backorder. No units at either warehouse and no demo unit to lend. CX24-UB: 5 at our supplier in New Jersey
as of today, not held.
4. Opened optics and licenses cannot be returned. Switches, 15% restocking within 30 days.
5. Net 30. Sales tax is added at invoice.
```

## Quote\_Fairlawn\_FC-26-2291.xlsx

[Open the file](inputs/Quote_Fairlawn_FC-26-2291.xlsx) · Excel workbook, 8 KB

**Sheet: Quote FC-26-2291**

| Fairlawn Cable &amp; Connector |   |   |   |   |   |
|---|---|---|---|---|---|
| 5209 Kenmoor Court, Landover, MD 20785    301-555-0164    counter@fairlawncable.net |   |   |   |   |   |
| Quote FC-26-2291    October 2, 2026    Good through November 2, 2026 |   |   |   |   |   |
| For: Swampoodle Transmission LLC, 616 North Capitol Street NW, Suite 310, Washington, DC 20001    Job: Roof Refresh |   |   |   |   |   |
| Part number | Description | Unit | Unit price | On hand | Lead time |
| C6A-IOP-1000 | Cat6A F/UTP, indoor/outdoor, UV and water-blocked, CMP, black | RL (1,000 ft) | 918 | 22 | Ships same day |
| C6A-IOP-500 | Cat6A F/UTP, indoor/outdoor, UV and water-blocked, CMP, black | RL (500 ft) | 489 | 9 | Ships same day |
| C6A-OSP-1000 | Cat6A F/UTP, outdoor, UV and gel-filled, CMX, black | RL (1,000 ft) | 512 | 40 | Ships same day |
| C6A-CMP-1000 | Cat6A U/UTP, indoor, CMP, blue | RL (1,000 ft) | 604 | 35 | Ships same day |
| FA4-SM-IOP-350 | 4-strand OS2 assembly, indoor/outdoor all-dielectric OFNP, LC/UPC both ends, 350 ft | EA | 498 | 3 | Ships same day |
| FA4-SM-IOP-400 | 4-strand OS2 assembly, indoor/outdoor all-dielectric OFNP, LC/UPC both ends, 400 ft | EA | 549 | 4 | Ships same day |
| FA4-SM-IOP-500 | 4-strand OS2 assembly, indoor/outdoor all-dielectric OFNP, LC/UPC both ends, 500 ft | EA | 641 | 2 | Ships same day |
| FA4-SM-CUSTOM | 4-strand OS2 assembly as above, cut to length, per ft plus \$210 ends | FT | 1.15 |   | 12 bus. days |
| FA4-OM4-IOP-400 | 4-strand OM4 assembly, indoor/outdoor all-dielectric OFNP, LC/UPC both ends, 400 ft | EA | 588 | 5 | Ships same day |
| FA4-SM-ARM-400 | 4-strand OS2 assembly, interlock armored OFCP, LC/UPC both ends, 400 ft | EA | 574 | 2 | Ships same day |
| PC-MM50-LCSC-3 | Patch cord, duplex OM3 50/125, LC/UPC to SC/UPC, 3 m | EA | 19.5 | 60 | Ships same day |
| PC-MM62-LCSC-3 | Patch cord, duplex 62.5/125, LC/UPC to SC/UPC, 3 m | EA | 18 | 44 | Ships same day |
| MCP-62-LCSC-3 | Mode conditioning patch cord, 62.5/125, LC to SC, 3 m | EA | 64 | 12 | Ships same day |
| PC-SM-LCSCU-S3 | Patch cord, simplex OS2, LC/UPC to SC/UPC, 3 m | EA | 14 | 80 | Ships same day |
| PC-SM-LCSCA-S3 | Patch cord, simplex OS2, LC/UPC to SC/APC, 3 m | EA | 18.5 | 36 | Ships same day |
| PC-SM-LCLC-D3 | Patch cord, duplex OS2, LC/UPC to LC/UPC, 3 m | EA | 16 | 100 | Ships same day |
| SPB-12 | Surge protector, wall box, 12 port, shielded, IDC in / RJ45 out, PoE+ 30 W | EA | 489 | 14 | Ships same day |
| SPB-12BT | Surge protector, wall box, 12 port, shielded, IDC in / RJ45 out, 802.3bt 90 W | EA | 648 | 6 | Ships same day |
| BJ-6A-67 | Bulkhead jack, Cat6A shielded, IDC rear, IP67 with cap | EA | 27.5 | 150 | Ships same day |
| FP-6A-5 | Field plug, Cat6A shielded, toolless, bag of 5 | BG | 49 | 30 | Ships same day |
| PB-6 | Position box, aluminum, NEMA 4X, six D-size cutouts | EA | 286 | 5 | Ships same day |
| EN-1614 | Enclosure, NEMA 4X, 16 x 14 x 8, back plate, 12 in. DIN rail, drain/vent plug, six D-size cutouts, two cable glands | EA | 238 | 4 | Ships same day |
| EN-2016 | Enclosure, NEMA 4X, 20 x 16 x 10, back plate, 18 in. DIN rail, drain/vent plug, six D-size cutouts, two cable glands | EA | 329 | 3 | Ships same day |
| WT-4-10 | Wire basket tray, 4 in., hot-dip galvanized, 10 ft section | EA | 58 | 60 | Ships same day |
| WT-SPL | Tray splice kit, one per joint | EA | 7.5 | 200 | Ships same day |
| RB-10 | Rooftop support block, rubber, non-penetrating, with strut and tray clamps | EA | 14.8 | 120 | Ships same day |
| PC-6A-3S | Patch cord, Cat6A shielded, 3 ft | EA | 7.1 | 300 | Ships same day |
| PC-6A-10S | Patch cord, Cat6A shielded, 10 ft | EA | 11.2 | 240 | Ships same day |
| PC-6A-10U | Patch cord, Cat6A unshielded, 10 ft | EA | 7.9 | 400 | Ships same day |
| DC-6A-6X | Device cord, Cat6A shielded, outdoor TPE, IP67 one end, 6 ft | EA | 23 | 70 | Ships same day |
| FS-PUT | Firestop putty, UL listed, re-enterable, 1 lb bar | EA | 31 | 40 | Ships same day |
| FC-CLK-LC | One-click fiber cleaner, LC 1.25 mm | EA | 44 | 18 | Ships same day |
| FC-CLK-SC | One-click fiber cleaner, SC 2.5 mm | EA | 44 | 18 | Ships same day |
| LB-UV | Self-laminating cable labels, UV rated, book of 120 | BK | 28 | 25 | Ships same day |
| CTZ-UV | Cable ties, UV black, 8 in., bag of 100 | BG | 12 | 90 | Ships same day |
| GW-6 | Ground wire, #6 stranded, green, per ft | FT | 1.35 | 900 | Ships same day |
| Stock orders in by noon are delivered in Washington the next business day. No deliveries Monday, October 12. |   |   |   |   |   |
| Delivery: \$28.00 per cable reel, either size. \$95.00 per order for tray. Everything else goes on the truck free. |   |   |   |   |   |
| Reels are sold whole. Cut cable and opened bags are not returnable. |   |   |   |   |   |
| Net 30. Tax added at invoice. |   |   |   |   |   |

## Quote\_Tidewater\_Test.eml

[Open the file](inputs/Quote_Tidewater_Test.eml) · email, 1 KB

```
From: Tidewater Test & Rental <desk@tidewatertestrental.com>
To: Reggie Reid <reggie.reid@swampoodletransmission.com>
Date: Fri, 02 Oct 2026 09:05:41 -0400
Subject: Quote T-40918: certifier rental, calibration, OTDR

Reggie,

Quote T-40918, good through October 30.

RENTAL, per week (7 days from delivery, return label in the case)
  CT600-WK   Halden CT-600 copper certifier, channel adapters        $695.00
  PLA-WK     Permanent link adapters for CT-600, pair                 $95.00
  MPA-WK     Modular plug adapter for CT-600, for links that end
             in a field plug                                          $60.00
  T400-WK    Tessaro T-400 OTDR, quad                                $385.00
  Shipping both ways, per rental                                      $58.00
  Every rental goes out with its calibration certificate, dated within 6 months.
  Two CT-600s are free for the week of October 19. Hold one with a PO by October 14.

CALIBRATION
  CAL-CT600  Your CT-600, with certificate                           $640.00
             15 business days from the day we receive it. No rush service this month.

SALE
  T-400      Tessaro T-400 OTDR, quad, new                         $6,950.00
             10 business days

Rentals and Calibration Desk
Tidewater Test & Rental, Norfolk, Virginia
757-555-0187
```

## Riser\_Fiber\_Test\_2026-09-24.pdf

[Open the file](inputs/Riser_Fiber_Test_2026-09-24.pdf) · PDF, 41 KB

```
Riser fiber test, Hub to PH-2
Tiber Building, 616 North Capitol Street NW. Tested Thursday, September 24, 2026 by Reggie Reid.
Instrument
Serial
Calibration due
Used for
Halden LT-40 light source and power meter
LT40-20931
02/19/2027
Loss, all strands
Tessaro T-400 OTDR (borrowed from Fairlawn, returned 9/25)
T4-7718
05/02/2027
Length, trace on R-SM-6
R-MM-12, multimode
Jacket print: AMERILUX 12F OFNR 62.5/125 MULTIMODE 04/1998 SEQ FT 02214. SC/UPC connectors both ends, in
panels. Length 287 ft (87.5 m).
Strand
850 nm
1300 nm
In use by
1
1.6 dB
1.1 dB
Old roof switch to Hub
2
1.7 dB
1.1 dB
Old roof switch to Hub
3
1.4 dB
0.9 dB
Building automation (Nathan Thomas)
4
1.5 dB
1.0 dB
Building automation (Nathan Thomas)
5
1.3 dB
0.8 dB
Dark
6
1.4 dB
0.9 dB
Dark
7
4.1 dB
3.6 dB
Dark
8
1.5 dB
1.0 dB
Dark
9
1.2 dB
0.8 dB
Dark
10
1.3 dB
0.8 dB
Dark
11
No light
No light
Dark
12
1.6 dB
1.0 dB
Dark
R-SM-6, single-mode
Jacket print: NORWELL 6F OFNP SM OS2 9/125 06/2013. SC/APC connectors both ends, in panels. Length 289 ft (88.1 m).
Strand
1310 nm
1550 nm
In use by
1
0.5 dB
0.5 dB
Third-floor tenant, leased from the building to 2029
2
0.6 dB
0.5 dB
Third-floor tenant, leased from the building to 2029
3
0.5 dB
0.4 dB
SDI transport frame, on air
4
0.6 dB
0.5 dB
SDI transport frame, on air
5
0.5 dB
0.5 dB
Dark
6
4.8 dB
9.6 dB
Dark. OTDR: single event at 41 m, inside the shaft between floors 6 and 7
Loss is end to end through both panel connectors, one direction, two-cord reference. All open ports cleaned and capped. We
can't get at strand 6 without opening the shaft, and that is a building permit.
```

## Roof\_Refresh\_Buy\_List\_May\_2026.xlsx

[Open the file](inputs/Roof_Refresh_Buy_List_May_2026.xlsx) · Excel workbook, 9 KB

**Sheet: Buy list**

| Roof Refresh: buy list |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| J. Long, 22 May 2026. Prices are spring budget numbers. |   |   |   |   |   |   |   |
| Line | Item | Part number | Qty | Est. each | Est. total | First call? | Note |
| 1 | Penthouse switch, 48 port | CX48-UB | 1 | 6200 | 6200 | Yes | One switch for all six positions and the APs |
| 2 | 10G optics | SFP-10G-SR | 4 | 80 | 320 | Yes | Two links to the Hub on the multimode riser |
| 3 | Patch cords, multimode | PC-MM50-LCSC-3 | 4 | 19 | 76 | Yes | Switch to riser panel, both ends |
| 4 | UPS | U1500RM | 1 | 1040 | 1040 | Yes | 603 W load, see Design Basis section 4 |
| 5 | UPS network card | U-NIC | 1 | 260 | 260 | Yes |   |
| 6 | Roof cable, Cat6A outdoor, 1,000 ft | C6A-OSP-1000 | 7 | 505 | 3535 | Yes | 6,740 ft on the Cable Schedule |
| 7 | Surge protectors, 12 port | SPB-12 | 3 | 480 | 1440 | Yes | 32 cables |
| 8 | Position boxes | PB-6 | 2 | 280 | 560 | Yes | P5 and P6 |
| 9 | Bulkhead jacks | BJ-6A-67 | 30 | 27 | 810 | Yes | 5 per box |
| 10 | Device cords, outdoor, 6 ft | DC-6A-6X | 24 | 22.5 | 540 | Yes | 4 per position |
| 11 | Patch cords, 10 ft | PC-6A-10S | 27 | 11 | 297 | Yes | Surge protector to switch |
| 12 | Field plugs, bag of 5 | FP-6A-5 | 1 | 48 | 48 | Yes | AP ends |
| 13 | Basket tray, 10 ft | WT-4-10 | 5 | 57 | 285 | Yes | P4 to P6, 50 ft on plan |
| 14 | Roof support blocks | RB-10 | 6 | 14.5 | 87 | Yes |   |
| 15 | Cable labels, UV | LB-UV | 1 | 28 | 28 | Yes |   |
| 16 | PTZ cameras | CV-30 | 6 | 2950 | 17700 | Yes | Order in summer, long lead |
| 17 | Encoder/decoders | EN-2 | 6 | 2480 | 14880 | Yes | Order in summer, long lead |
| 18 | Intercom/IFB panels | TP-4 | 6 | 890 | 5340 | Yes | Order in summer, long lead |
| 19 | Roof access points with mounts | RW-6E | 2 | 740 | 1480 | Yes |   |
| 20 | C-band LNB, replace like for like | NL-3742 | 1 | 310 | 310 | Yes | Return channel is noisy |
| 21 | Calibrate the CT-600 | CAL-CT600 | 1 | 640 | 640 | Yes | Due in August. Needed for the roof test |
| 22 | Cold spare switch | CX24-UB | 1 | 3550 | 3550 | If it fits | Shelf spare for PH-2 |
| 23 | OTDR | T-400 | 1 | 6900 | 6900 | If it fits | We keep borrowing one |
| 24 | Label printer | LBL-P300 | 1 | 380 | 380 | If it fits |   |
|   |   |   |   | Total | 66706 |   |   |

**Sheet: Cable schedule**

| Cable schedule, PH-2 to roof |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Route lengths scaled from T-1. Length = route + 25 ft. |   |   |   |   |   |   |
| Cable ID | From | To | Serves | Route (ft) | Length (ft) | Type |
| P1-1 | PH-2 | Position 1 | PTZ camera | 85 | 110 | Cat6A F/UTP |
| P1-2 | PH-2 | Position 1 | Encoder port A | 85 | 110 | Cat6A F/UTP |
| P1-3 | PH-2 | Position 1 | Encoder port B | 85 | 110 | Cat6A F/UTP |
| P1-4 | PH-2 | Position 1 | Intercom/IFB panel | 85 | 110 | Cat6A F/UTP |
| P1-5 | PH-2 | Position 1 | Spare | 85 | 110 | Cat6A F/UTP |
| P2-1 | PH-2 | Position 2 | PTZ camera | 130 | 155 | Cat6A F/UTP |
| P2-2 | PH-2 | Position 2 | Encoder port A | 130 | 155 | Cat6A F/UTP |
| P2-3 | PH-2 | Position 2 | Encoder port B | 130 | 155 | Cat6A F/UTP |
| P2-4 | PH-2 | Position 2 | Intercom/IFB panel | 130 | 155 | Cat6A F/UTP |
| P2-5 | PH-2 | Position 2 | Spare | 130 | 155 | Cat6A F/UTP |
| P3-1 | PH-2 | Position 3 | PTZ camera | 175 | 200 | Cat6A F/UTP |
| P3-2 | PH-2 | Position 3 | Encoder port A | 175 | 200 | Cat6A F/UTP |
| P3-3 | PH-2 | Position 3 | Encoder port B | 175 | 200 | Cat6A F/UTP |
| P3-4 | PH-2 | Position 3 | Intercom/IFB panel | 175 | 200 | Cat6A F/UTP |
| P3-5 | PH-2 | Position 3 | Spare | 175 | 200 | Cat6A F/UTP |
| P4-1 | PH-2 | Position 4 | PTZ camera | 220 | 245 | Cat6A F/UTP |
| P4-2 | PH-2 | Position 4 | Encoder port A | 220 | 245 | Cat6A F/UTP |
| P4-3 | PH-2 | Position 4 | Encoder port B | 220 | 245 | Cat6A F/UTP |
| P4-4 | PH-2 | Position 4 | Intercom/IFB panel | 220 | 245 | Cat6A F/UTP |
| P4-5 | PH-2 | Position 4 | Spare | 220 | 245 | Cat6A F/UTP |
| P5-1 | PH-2 | Position 5 | PTZ camera | 245 | 270 | Cat6A F/UTP |
| P5-2 | PH-2 | Position 5 | Encoder port A | 245 | 270 | Cat6A F/UTP |
| P5-3 | PH-2 | Position 5 | Encoder port B | 245 | 270 | Cat6A F/UTP |
| P5-4 | PH-2 | Position 5 | Intercom/IFB panel | 245 | 270 | Cat6A F/UTP |
| P5-5 | PH-2 | Position 5 | Spare | 245 | 270 | Cat6A F/UTP |
| P6-1 | PH-2 | Position 6 | PTZ camera | 270 | 295 | Cat6A F/UTP |
| P6-2 | PH-2 | Position 6 | Encoder port A | 270 | 295 | Cat6A F/UTP |
| P6-3 | PH-2 | Position 6 | Encoder port B | 270 | 295 | Cat6A F/UTP |
| P6-4 | PH-2 | Position 6 | Intercom/IFB panel | 270 | 295 | Cat6A F/UTP |
| P6-5 | PH-2 | Position 6 | Spare | 270 | 295 | Cat6A F/UTP |
| AP-E | PH-2 | AP-E | Access point | 120 | 145 | Cat6A F/UTP |
| AP-W | PH-2 | AP-W | Access point | 195 | 220 | Cat6A F/UTP |
|   |   |   |   | Total | 6740 |   |

## Roof\_Refresh\_Design\_Basis\_RevC.pdf

[Open the file](inputs/Roof_Refresh_Design_Basis_RevC.pdf) · PDF, 49 KB

```
--- page 1 of 5 ---
Swampoodle Transmission LLC    Roof Refresh, Design Basis, Rev C
Page 1
Roof Refresh: Design Basis
Six live positions, roof network and PH-2 closet. Rev C, 22 May 2026. Prepared by Jacqueline Long.
1. What we are building
Swampoodle runs the live roof at the Tiber Building, 616 North Capitol Street NW. Four positions are in use. The refresh
rebuilds the cabling and network for all four and adds Positions 5 and 6 west of them on the south parapet. Every
position becomes a network position: a remote camera, an encoder/decoder, an intercom and IFB panel, all fed from the
penthouse closet (PH-2) and carried to the Hub in Suite 310 over the building riser.
Deadline is the midterm election, Tuesday 3 November 2026. After the election the old SDI transport frame comes out of
PH-2.
2. Equipment at each position
Device
Qty per position
Cables
Power
PTZ camera, Calder CV-30
1
1
PoE from PH-2
Encoder/decoder, Brightwater EN-2
1
2 (A control, B media)
PoE on port A
Intercom/IFB panel, Telos-Park TP-4
1
1
PoE from PH-2
Spare cable
1
None
Two roof access points (AP-E between Positions 1 and 2, AP-W between Positions 3 and 4) take one cable each. They
end in a field plug straight into the AP, no box.
The closet also has the roof door controller (one switch port, cord in place) and the UPS management card (one switch
port).
3. Cable
• Category 6A, shielded, 23 AWG, for all copper on the roof.
• Add 25 ft to every route length: 15 ft service loop at the box and 10 ft in the closet.
• One spare cable to every position, landed and labeled at both ends.
• No splices and no couplers between the closet and the box. Every run is one piece.
• Route lengths are on the Cable Schedule tab of the buy list. They are scaled off T-1 and need to be walked.
4. Closet PH-2
Switch, UPS and surge protectors are new. Surge protectors go on the plywood beside the cabinet, not in it. The
plywood is where the roof cables end. Cabinet layout as found is on T-3.
UPS load, typical draw: cameras 132 W, encoders 96 W, intercom 48 W, access points 28 W, switch 95 W. That is 399
W, or 438 W at the switch input at 91% supply efficiency. Add the SDI frame (140 W) and door controller (25 W): 603 W.
5. Riser
Two fiber cables run from the Hub to PH-2, one multimode and one single-mode, both put in by earlier tenants. Plan
length is about 290 ft. Two 10G links from the new switch to the Hub core. Both cables to be tested end to end before
the optics are bought.
6. Testing
Certify every copper link to Category 6A, spares included. Loss test on every fiber strand used.
7. Outside this package
Position lighting, client cameras, the Ku-band uplink, the Hub core switch, the roof receptacles for Positions 5 and 6
(electrician, September).

--- page 2 of 5 ---
Swampoodle Transmission LLC    Roof Refresh, Design Basis, Rev C
Page 2
Drawings
T-1 Roof plan. T-2 One-line, roof network. T-3 PH-2 rack and typical position box.

--- page 3 of 5 ---
Swampoodle Transmission LLC    Roof Refresh, Design Basis, Rev C
Page 3
SWAMPOODLE TRANSMISSION LLC
Roof plan
Rev C  22 May 2026   Drawn: J. Long   Not to scale
T-1
ELEVATOR
MACHINE ROOM
PH-1
PENTHOUSE
Closet PH-2
riser to Hub
roof sleeve
MECHANICAL SCREEN
AHU-1, AHU-2, cooling tower
3.7 m
C-band receive
P1
P2
P3
P4
P5
P6
AP-E
AP-W
existing tray to P4
new tray P4 to P6
SOUTH PARAPET: CAPITOL SIGHTLINE
N
P1 to P4 existing.  P5 and P6 new (shaded).  Route lengths on the cable schedule are scaled from this plan.
All cables leave PH-2 above the ceiling and reach the roof through the sleeve in the south penthouse wall.

--- page 4 of 5 ---
Swampoodle Transmission LLC    Roof Refresh, Design Basis, Rev C
Page 4
SWAMPOODLE TRANSMISSION LLC
One-line, roof network
Rev C  22 May 2026   Drawn: J. Long   
T-2
HUB, Suite 310
Core switch CX-7024F (existing)
SFP+ ports 23 and 24 open
On Hub plant UPS
PENTHOUSE CLOSET PH-2
New 48-port PoE switch
UPS
10G A
10G B
riser fiber
ROOF WI-FI
AP-E, AP-W
1 cable each, PoE
POSITION 1
4 working cables
1 spare
POSITION 2
4 working cables
1 spare
POSITION 3
4 working cables
1 spare
POSITION 4
4 working cables
1 spare
POSITION 5
4 working cables
1 spare
POSITION 6
4 working cables
1 spare
AT EACH POSITION
Cable 1   PTZ camera CV-30 (PoE)
Cable 2   Encoder EN-2, port A, control (PoE)
Cable 3   Encoder EN-2, port B, media (no PoE)
Cable 4   Intercom/IFB panel TP-4 (PoE)
Cable 5   Spare, terminated and capped in the box
Traffic
Up to 320 Mb/s per position, both ways.
Six positions: 1.92 Gb/s.

--- page 5 of 5 ---
Swampoodle Transmission LLC    Roof Refresh, Design Basis, Rev C
Page 5
SWAMPOODLE TRANSMISSION LLC
PH-2 rack and typical position box
Rev C  22 May 2026   Drawn: J. Long   Not to scale
T-3
PH-2 CABINET, 12U, 19 in., AS FOUND
Riser panel R-MM-12, SC/UPC
stays
Riser panel R-SM-6, SC/APC
stays
Horizontal cable manager
stays
Old 1G PoE switch
comes out
SDI/fiber transport frame
stays until after 6 Nov
Roof door controller, on shelf
stays
Open
Open
UPS, 1500 VA / 1000 W (2019)
comes out
1
2
3
4
5
6
7
8
9
10
11
12
Inside depth 28 in. Cabinet stands on the floor. Ground bar on the wall, 4 ft away.
Circuit PH-14: 120 V, 20 A, dedicated, one NEMA 5-20 duplex.
TYPICAL POSITION BOX (PB-6)
PTZ
ENC A
ENC B
IFB
SPARE
blank
• 5 bulkhead jacks, IDC rear, one per cable
• 4 outdoor device cords, 6 ft, one per working jack
• 15 ft service loop coiled behind the box
• At PH-2 each cable punches down on the surge
   protector; one 10 ft shielded cord per working
   cable from surge protector to switch
```

## Roof\_Walk\_Notes\_2026-09-29.docx

[Open the file](inputs/Roof_Walk_Notes_2026-09-29.docx) · Word document, 109 KB

#### Roof walk, Tuesday, September 29, 2026

Reggie Reid. Dry, 71 F, light wind. Nathan let me up at 1:30, off the roof at 5:15.

##### Route lengths

Wheel on the roof, tape in the ceiling. From the plywood in PH-2, up and across the ceiling, out the sleeve, along the tray, down to the box. No slack in these numbers. About 35 ft of every run is above the closet and corridor ceiling.

| **To** | **Measured (ft)** | **Plan (ft)** |
|--------|-------------------|---------------|
| P1     | 92                | 85            |
| P2     | 141               | 130           |
| P3     | 187               | 175           |
| P4     | 236               | 220           |
| P5     | 262               | 245           |
| P6     | 338               | 270           |
| AP-E   | 128               | 120           |
| AP-W   | 205               | 195           |

P6 is not where the drawing has it. Isabella came up with us on the 22nd and picked a spot farther west, past the davit, where the flagpole is out of the dome shot. The electrician set the receptacle there the same day, so that is where it lives.

##### Tray

The tray we have is sound and has room. It stops at P4. From the end of it to P5 is 26 ft of open membrane, then another 76 ft to P6. Nothing to strap to on the parapet.

##### Boxes

P1 to P4 have their PB-6 boxes up. Gutted them last month, gaskets are good, cutouts are clean. P5 and P6 have posts and nothing on them.

##### Power

Every position has a 20 A GFCI, P5 and P6 included. They are all on house panel RP-A. PH-2 is on its own circuit, PH-14. I looked for somewhere else to land cable at the west end. The only room there is the elevator machine room, and Nathan says no tenant gear goes in it, ever.

##### C-band dish

This is the return channel every position watches, at 1074 on the L-band side. It has been breaking up since the spring. It is clean at 5 in the morning and bad from mid-afternoon to about 11 at night. Receiver C/N goes from 13 dB to 4.

- LNB is the standard 3.7 to 4.2, local oscillator 5150. Current draw is 210 mA, normal.

- Put our bench spare LNB on. Same thing, same picture.

- Feed window is dry. Connectors remade, no change. IFL cable sweeps fine.

- Photo below is the analyzer on the IFL at 4:42 pm. The carriers we use are the four on the left.

(picture)

##### Other

- The roof sleeve and the floor sleeve at PH-2 are both packed with putty. It will have to come out to pull and go back in. One bar each.

- Old cable in the tray stays until after the election. There is room over it.

- Counted the stock room on the 28th. It is in the purchasing workbook.
