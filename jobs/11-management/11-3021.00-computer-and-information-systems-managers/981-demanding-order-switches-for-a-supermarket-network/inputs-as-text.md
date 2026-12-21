# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AFE-26-0388\_Authorization.docx

[Open the file](inputs/AFE-26-0388_Authorization.docx) · Word document, 37 KB

| **Field**                   | **Entry**                                   |
|-----------------------------|---------------------------------------------|
| Project                     | Store LAN Refresh FY26, Phase 2 (equipment) |
| Amount authorized           | \$1,445,000                                 |
| Approved                    | Capital Committee, 28 April 2026            |
| Project owner               | Theresa Dubois, VP, Infrastructure          |
| Sourcing                    | Cheryl Watkins, Strategic Sourcing          |
| Orders may be released from | Monday 1 June 2026                          |
| Cost center / account       | 4410-IT-STORE / 15720                       |

#### Covered

Switches, power supplies, optics, stacking cables, prepaid support, and inbound freight to the staging dock.

#### Not covered

Installation labor (AFE-26-0391), fibre or electrical work, and sales and use tax. Tax is self-assessed by Corporate Tax under our direct pay permit and is charged to a separate account. It does not appear on purchase orders and does not count against this authorization.

#### Conditions on this purchase

1.  Total purchase order value, all suppliers, stays within the amount authorized. The committee will not hear a supplement this fiscal year.

2.  Award to one supplier or split between two. No more than two suppliers.

3.  One purchase order per supplier, with scheduled deliveries by wave.

4.  Credits, rebates and trade-in allowances that depend on something we have yet to do are not counted as savings.

5.  Suppliers are compared at their price for what we will order from them, delivered.

6.  Payment on delivery against net terms. No deposits.

7.  Ship to: Rusk-Tillman Staging, Theodore Distribution Center, Dock 14, 6150 Rangeline Service Rd, Theodore, AL 36582.

## Kestrane\_KX4300\_Data\_Sheet.pdf

[Open the file](inputs/Kestrane_KX4300_Data_Sheet.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
Kestrane Networks   DS-KX4300-11   Specifications subject to change
Page 1
Kestrane KX4300 Series
Fixed-configuration stackable access switches  |  Data sheet DS-KX4300-11  |  January 2026
The KX4300 series is a line of 1 RU access switches for retail, clinic and branch closets. All models run KX-OS 9,
forward at line rate on every port and stack up to eight members. The series replaces KX2900, which leaves support
on 31 December 2026.
Models
Model
Access ports
Of which multigig
PoE type by port
Uplinks
KX4324P
24 x 10/100/1000BASE-T
none
24 x IEEE 802.3at Type 2
4 x SFP+
KX4324U
24
8 x
100M/1G/2.5G/5GBASE-T
16 x 802.3at Type 2; 8 x 802.3bt
Type 3
4 x SFP+
KX4348P
48 x 10/100/1000BASE-T
none
48 x IEEE 802.3at Type 2
4 x SFP+
KX4348U
48
12 x
100M/1G/2.5G/5GBASE-T
36 x 802.3at Type 2; 12 x 802.3bt
Type 3
4 x SFP+
On U models only the multigig ports are 802.3bt. The 802.3bt ports also serve lower-class devices at any listed speed.
Power supplies and PoE budget
Each chassis has two hot-swap supply bays and ships with both empty. Order one or two supplies per chassis.
Supplies in one chassis must be the same rating. With two fitted, the supplies share load and the combined budget
below applies; if either fails, the chassis falls back at once to the one-supply budget.
Model
1 x PS-715
1 x PS-1100
2 x PS-715
2 x PS-1100
KX4324P
445 W
720 W
720 W
720 W
KX4324U
425 W
800 W
960 W
960 W
KX4348P
435 W
820 W
1,150 W
1,440 W
KX4348U
390 W
775 W
1,105 W
1,800 W
Figures are power available to PoE ports after system load, at 100-127 V AC, 50 C. Each chassis has its own budget. PoE power is not
shared between stack members.
How PoE power is assigned
When a powered device is detected, the switch reads its IEEE class and reserves the full source power for that class
on the port. The reservation is held for as long as the device is connected and is charged against the chassis budget
whatever the device is drawing at the time. When the next reservation would exceed the budget, the port is refused
power and the switch logs POE-4-DENY. After a power interruption all ports are re-admitted in port order.
Measured draw is reported by show power inline for information. It does not change the reservation. LLDP power
negotiation is not supported in KX-OS 9.

--- page 2 of 2 ---
Kestrane Networks   DS-KX4300-11   Specifications subject to change
Page 2
Stacking
Two StackLink ports on the rear of every chassis. Stack bandwidth is 320 Gb/s in a closed ring and 160 Gb/s if the
ring is open. KX4300 models may be mixed in one stack. StackLink cables are ordered separately; one CAB-STK1 is
one cable. No cable is included with the chassis.
Optics
SFP+ slots accept the modules below at 10 Gb/s or, where shown, 1 Gb/s. Both ends of a link must use the same
module type. Modules are sold singly and none are included with the chassis.
Part
Interface
Wavelength
Rate
Connector
SFP-10G-SR
10GBASE-SR
850 nm
10 Gb/s
Duplex LC
SFP-10G-LRM
10GBASE-LRM
1310 nm
10 Gb/s
Duplex LC
SFP-10G-LR
10GBASE-LR
1310 nm
10 Gb/s
Duplex LC
SFP-1G-SX
1000BASE-SX
850 nm
1 Gb/s
Duplex LC
Operating distance is as given in IEEE 802.3 for the interface and the installed fibre grade. 10GBASE-LR is for single-mode fibre. On this
platform SFP-10G-LRM does not need a mode-conditioning patch cord.
Physical and environmental
Item
24-port models
48-port models
Height
1 RU
1 RU
Depth with supplies
16.1 in
18.4 in
Weight, two supplies
14.2 lb
17.9 lb
Operating temperature
-5 to 50 C
-5 to 50 C
AC input, PS-715
100-240 V, 9.6 A max
100-240 V, 9.6 A max
AC input, PS-1100
100-240 V, 12.0 A max at 100-127 V
100-240 V, 12.0 A max at 100-127 V
Power cord
NEMA 5-15P, one per supply, included
NEMA 5-15P, one per supply, included
MTBF at 25 C
391,000 h
334,000 h
Software
KX-OS 9 is included with the chassis for its life, with no feature licence. It covers 802.1X with MAB fallback, per-port
VLAN assignment, OSPF stub, NetFlow v9 export, DHCP snooping, dynamic ARP inspection and MACsec on uplinks.
Software updates need an active support contract.
Support parts
SUP5-NBD-(model): five years, next-business-day advance replacement, software updates and technical assistance.
SUP3-NBD-(model): the same for three years. Contracts are registered by serial number through a Kestrane Select
partner.
```

## Phase2\_Closet\_Survey.xlsx

[Open the file](inputs/Phase2_Closet_Survey.xlsx) · Excel workbook, 15 KB

**Sheet: Closets**

| Phase 2 closet survey - physical plant |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Field Engineering. Walked 2 Mar - 24 Apr 2026. Endpoint counts by closet are in the companion CSV. |   |   |   |   |   |   |   |   |   |   |   |   |
| Closet ID | Store | Closet | Location in store | Fibre to MDF | Route length to MDF, ft (incl. slack) | Strands (total / dark) | Circuit | Rack units free | Existing switches (KX2900) | Surveyed | By | Notes |
| 0104-MDF | 104 | MDF | Receiving corridor | - |   | - | 20 A dedicated, 5-20R quad | 6 | 2 | 2026-04-10 | K. Padilla | Keep POS VLAN patching in blue |
| 0104-IDF1 | 104 | IDF1 | Produce prep | 62.5/125 OM1 | 404 | 6 / 4 | 20 A dedicated, 5-20R quad | 11 | 1 | 2026-04-10 | M. Evans |   |
| 0104-IDF2 | 104 | IDF2 | Meat prep corridor | 62.5/125 OM1 | 406 | 6 / 4 | 20 A dedicated, 5-20R quad | 14 | 1 | 2026-04-10 | M. Evans |   |
| 0107-MDF | 107 | MDF | Receiving corridor | - |   | - | 20 A dedicated, 5-20R quad | 12 | 2 | 2026-03-09 | K. Padilla |   |
| 0107-IDF1 | 107 | IDF1 | Front end soffit cabinet | 62.5/125 OM1 | 417 | 6 / 5 | 20 A dedicated, 5-20R quad | 11 | 1 | 2026-03-09 | M. Evans | Length from as-built, agrees with OTDR |
| 0107-IDF2 | 107 | IDF2 | Meat prep corridor | 62.5/125 OM1 | 263 | 12 / 8 | 20 A dedicated, 5-20R quad | 12 | 1 | 2026-03-09 | K. Padilla | Cabinet key with store manager |
| 0107-FUEL | 107 | FUEL | Fuel kiosk cabinet | 9/125 OS2 | 575 | 12 / 10 | 20 A dedicated, 5-20R quad | 8 | 1 | 2026-03-09 | M. Evans |   |
| 0109-MDF | 109 | MDF | Receiving corridor | - |   | - | 20 A dedicated, 5-20R quad | 8 | 2 | 2026-03-23 | M. Evans | Cabinet key with store manager |
| 0109-IDF1 | 109 | IDF1 | Produce prep | 62.5/125 OM1 | 461 | 12 / 8 | 20 A dedicated, 5-20R quad | 10 | 1 | 2026-03-23 | M. Evans | AP count includes units boxed on site, to be hung at cutover |
| 0112-MDF | 112 | MDF | Manager office | - |   | - | 20 A dedicated, 5-20R quad | 6 | 2 | 2026-04-13 | M. Evans | Label missing on patch panel B |
| 0112-IDF1 | 112 | IDF1 | Pharmacy back room | 62.5/125 OM1 | 313 | 6 / 4 | 20 A dedicated, 5-20R quad | 14 | 1 | 2026-04-13 | K. Padilla | Two dead drops not counted |
| 0112-IDF2 | 112 | IDF2 | Dairy box catwalk | 62.5/125 OM1 | 295 | 12 / 8 | 20 A dedicated, 5-20R quad | 13 | 1 | 2026-04-13 | K. Padilla |   |
| 0112-FUEL | 112 | FUEL | Fuel kiosk cabinet | 62.5/125 OM1 | 613 | 12 / 8 | 20 A dedicated, 5-20R quad | 14 | 1 | 2026-04-13 | M. Evans | Length from as-built, agrees with OTDR |
| 0115-MDF | 115 | MDF | Receiving corridor | - |   | - | 20 A dedicated, 5-20R quad | 5 | 2 | 2026-03-12 | M. Evans |   |
| 0115-IDF1 | 115 | IDF1 | Produce prep | 62.5/125 OM1 | 287 | 12 / 10 | 20 A dedicated, 5-20R quad | 14 | 1 | 2026-03-12 | K. Padilla |   |
| 0115-IDF2 | 115 | IDF2 | Bakery | 62.5/125 OM1 | 321 | 6 / 4 | 20 A dedicated, 5-20R quad | 7 | 1 | 2026-03-12 | K. Padilla | Keep POS VLAN patching in blue |
| 0115-FUEL | 115 | FUEL | Fuel kiosk cabinet | 62.5/125 OM1 | 487 | 6 / 4 | 20 A dedicated, 5-20R quad | 13 | 1 | 2026-03-12 | M. Evans |   |
| 0118-MDF | 118 | MDF | Back office mezzanine | - |   | - | 20 A dedicated, 5-20R quad | 7 | 2 | 2026-04-02 | M. Evans | Fan tray noisy, reported to Facilities |
| 0118-IDF1 | 118 | IDF1 | Front end soffit cabinet | 62.5/125 OM1 | 422 | 6 / 4 | 20 A dedicated, 5-20R quad | 5 | 1 | 2026-04-02 | K. Padilla | Keep POS VLAN patching in blue |
| 0118-IDF2 | 118 | IDF2 | Garden end wall | 62.5/125 OM1 | 332 | 12 / 10 | 20 A dedicated, 5-20R quad | 12 | 1 | 2026-04-02 | M. Evans | Ladder access only |
| 0118-FUEL | 118 | FUEL | Fuel kiosk cabinet | 9/125 OS2 | 837 | 12 / 10 | 20 A dedicated, 5-20R quad | 6 | 1 | 2026-04-02 | M. Evans | Wipe down cabinet before install |
| 0121-MDF | 121 | MDF | Receiving corridor | - |   | - | 20 A dedicated, 5-20R quad | 9 | 2 | 2026-04-23 | K. Padilla | Ladder access only |
| 0121-IDF1 | 121 | IDF1 | Deli cooler wall | 50/125 OM2 | 436 | 6 / 4 | 20 A dedicated, 5-20R quad | 11 | 1 | 2026-04-23 | K. Padilla |   |
| 0123-MDF | 123 | MDF | Cash office | - |   | - | 20 A dedicated, 5-20R quad | 14 | 2 | 2026-03-16 | M. Evans |   |
| 0123-IDF1 | 123 | IDF1 | Front end soffit cabinet | 50/125 OM3 | 291 | 12 / 8 | 20 A dedicated, 5-20R quad | 14 | 1 | 2026-03-16 | M. Evans |   |
| 0126-MDF | 126 | MDF | Back office mezzanine | - |   | - | 20 A dedicated, 5-20R quad | 9 | 2 | 2026-04-06 | M. Evans | Two dead drops not counted |
| 0126-IDF1 | 126 | IDF1 | Deli cooler wall | 50/125 OM3 | 206 | 6 / 4 | 20 A dedicated, 5-20R quad | 10 | 1 | 2026-04-06 | K. Padilla | AP count includes units boxed on site, to be hung at cutover |
| 0126-FUEL | 126 | FUEL | Fuel kiosk cabinet | 9/125 OS2 | 738 | 12 / 10 | 20 A dedicated, 5-20R quad | 7 | 1 | 2026-04-06 | K. Padilla |   |
| 0129-MDF | 129 | MDF | Manager office | - |   | - | 20 A dedicated, 5-20R quad | 14 | 2 | 2026-03-04 | M. Evans |   |
| 0129-IDF1 | 129 | IDF1 | Produce prep | 50/125 OM3 | 318 | 6 / 5 | 20 A dedicated, 5-20R quad | 10 | 1 | 2026-03-04 | M. Evans | Length from as-built, agrees with OTDR |
| 0129-IDF2 | 129 | IDF2 | Dairy box catwalk | 50/125 OM3 | 339 | 6 / 5 | 20 A dedicated, 5-20R quad | 6 | 1 | 2026-03-04 | K. Padilla | Ladder access only |
| 0129-FUEL | 129 | FUEL | Fuel kiosk cabinet | 9/125 OS2 | 536 | 6 / 4 | 20 A dedicated, 5-20R quad | 6 | 1 | 2026-03-04 | K. Padilla |   |
| 0132-MDF | 132 | MDF | Receiving corridor | - |   | - | 20 A dedicated, 5-20R quad | 7 | 2 | 2026-03-25 | M. Evans | Two dead drops not counted |
| 0132-IDF1 | 132 | IDF1 | Produce prep | 62.5/125 OM1 | 348 | 6 / 4 | 20 A dedicated, 5-20R quad | 11 | 1 | 2026-03-25 | M. Evans |   |
| 0132-IDF2 | 132 | IDF2 | Bakery | 62.5/125 OM1 | 341 | 12 / 10 | 20 A dedicated, 5-20R quad | 12 | 1 | 2026-03-25 | K. Padilla |   |
| 0132-FUEL | 132 | FUEL | Fuel kiosk cabinet | 9/125 OS2 | 529 | 12 / 10 | 20 A dedicated, 5-20R quad | 14 | 1 | 2026-03-25 | M. Evans | Fan tray noisy, reported to Facilities |
| 0135-MDF | 135 | MDF | Cash office | - |   | - | 20 A dedicated, 5-20R quad | 7 | 2 | 2026-04-15 | M. Evans |   |
| 0135-IDF1 | 135 | IDF1 | Produce prep | 62.5/125 OM1 | 212 | 6 / 5 | 20 A dedicated, 5-20R quad | 6 | 1 | 2026-04-15 | K. Padilla |   |
| 0135-IDF2 | 135 | IDF2 | Meat prep corridor | 62.5/125 OM1 | 215 | 6 / 4 | 20 A dedicated, 5-20R quad | 13 | 1 | 2026-04-15 | M. Evans |   |
| 0135-FUEL | 135 | FUEL | Fuel kiosk cabinet | 62.5/125 OM1 | 769 | 6 / 4 | 20 A dedicated, 5-20R quad | 6 | 1 | 2026-04-15 | M. Evans |   |
| 0138-MDF | 138 | MDF | Receiving corridor | - |   | - | 20 A dedicated, 5-20R quad | 9 | 2 | 2026-03-16 | M. Evans |   |
| 0138-IDF1 | 138 | IDF1 | Deli cooler wall | 50/125 OM2 | 377 | 12 / 8 | 20 A dedicated, 5-20R quad | 13 | 1 | 2026-03-16 | K. Padilla |   |
| 0138-IDF2 | 138 | IDF2 | Garden end wall | 50/125 OM2 | 328 | 6 / 4 | 20 A dedicated, 5-20R quad | 8 | 1 | 2026-03-16 | M. Evans | Label missing on patch panel B |
| 0138-FUEL | 138 | FUEL | Fuel kiosk cabinet | 9/125 OS2 | 606 | 12 / 10 | 20 A dedicated, 5-20R quad | 6 | 1 | 2026-03-16 | K. Padilla | Fan tray noisy, reported to Facilities |
| 0141-MDF | 141 | MDF | Cash office | - |   | - | 20 A dedicated, 5-20R quad | 14 | 2 | 2026-04-06 | M. Evans |   |
| 0141-IDF1 | 141 | IDF1 | Front end soffit cabinet | 62.5/125 OM1 | 480 | 6 / 4 | 20 A dedicated, 5-20R quad | 7 | 1 | 2026-04-06 | K. Padilla |   |
| 0141-FUEL | 141 | FUEL | Fuel kiosk cabinet | 62.5/125 OM1 | 500 | 6 / 5 | 20 A dedicated, 5-20R quad | 13 | 1 | 2026-04-06 | M. Evans |   |
| 0144-MDF | 144 | MDF | Back office mezzanine | - |   | - | 20 A dedicated, 5-20R quad | 5 | 2 | 2026-03-03 | M. Evans | Cabinet key with store manager |
| 0144-IDF1 | 144 | IDF1 | Front end soffit cabinet | 62.5/125 OM1 | 268 | 6 / 4 | 20 A dedicated, 5-20R quad | 14 | 1 | 2026-03-03 | M. Evans |   |
| 0144-FUEL | 144 | FUEL | Fuel kiosk cabinet | 62.5/125 OM1 | 598 | 12 / 8 | 20 A dedicated, 5-20R quad | 14 | 1 | 2026-03-03 | K. Padilla | Keep POS VLAN patching in blue |
| 0147-MDF | 147 | MDF | Cash office | - |   | - | 20 A dedicated, 5-20R quad | 9 | 2 | 2026-03-24 | K. Padilla | Two dead drops not counted |
| 0147-IDF1 | 147 | IDF1 | Pharmacy back room | 62.5/125 OM1 | 262 | 12 / 10 | 20 A dedicated, 5-20R quad | 6 | 1 | 2026-03-24 | M. Evans | Keep POS VLAN patching in blue |
| 0147-IDF2 | 147 | IDF2 | Dairy box catwalk | 62.5/125 OM1 | 438 | 6 / 4 | 20 A dedicated, 5-20R quad | 14 | 1 | 2026-03-24 | M. Evans | Length from as-built, agrees with OTDR |
| 0150-MDF | 150 | MDF | Back office mezzanine | - |   | - | 20 A dedicated, 5-20R quad | 14 | 2 | 2026-04-14 | M. Evans | Wipe down cabinet before install |
| 0150-IDF1 | 150 | IDF1 | Produce prep | 50/125 OM3 | 280 | 12 / 8 | 20 A dedicated, 5-20R quad | 11 | 1 | 2026-04-14 | M. Evans | Fan tray noisy, reported to Facilities |
| 0150-FUEL | 150 | FUEL | Fuel kiosk cabinet | 9/125 OS2 | 476 | 6 / 5 | 20 A dedicated, 5-20R quad | 11 | 1 | 2026-04-14 | M. Evans |   |
| 0153-MDF | 153 | MDF | Cash office | - |   | - | 20 A dedicated, 5-20R quad | 13 | 2 | 2026-03-13 | K. Padilla |   |

… (95 more rows in the original file)

## Phase2\_Cutover\_Calendar\_rev3.xlsx

[Open the file](inputs/Phase2_Cutover_Calendar_rev3.xlsx) · Excel workbook, 8 KB

**Sheet: Stores**

| Store LAN Refresh FY26 - Phase 2 cutover calendar |   |   |   |   |   |
|---|---|---|---|---|---|
| Store Operations / P. Duncan    Published 14 Apr 2026    Rev 3 |   |   |   |   |   |
| Store | Location | State | Wave | Cutover night | Store manager briefed |
| 221 | Picayune - Memorial Blvd | MS | 1 | 2026-07-13 | Y |
| 115 | Daphne - Hwy 98 | AL | 1 | 2026-07-14 | Y |
| 415 | Mandeville - Florida St | LA | 1 | 2026-07-16 | Y |
| 224 | Wiggins - Magnolia Dr | MS | 1 | 2026-07-20 | Y |
| 218 | Long Beach - Klondyke Rd | MS | 1 | 2026-07-22 | Y |
| 141 | Bayou La Batre - Wintzell Ave | AL | 1 | 2026-07-23 | Y |
| 239 | D'Iberville - Sangani Blvd | MS | 1 | 2026-07-27 | Y |
| 153 | Troy - Hwy 231 | AL | 1 | 2026-07-29 | Y |
| 147 | Enterprise - Boll Weevil Cir | AL | 1 | 2026-07-30 | Y |
| 206 | Moss Point - Main St | MS | 1 | 2026-08-04 | Y |
| 406 | Covington - Hwy 190 | LA | 1 | 2026-08-05 | N |
| 121 | Foley - Hwy 59 | AL | 2 | 2026-08-10 | N |
| 129 | Atmore - Nashville Ave | AL | 2 | 2026-08-11 | Y |
| 233 | Lucedale - Winter St | MS | 2 | 2026-08-12 | Y |
| 309 | Gulf Breeze - Hwy 98 | FL | 2 | 2026-08-17 | Y |
| 306 | Pensacola - Mobile Hwy | FL | 2 | 2026-08-18 | N |
| 230 | Laurel - 16th Ave | MS | 2 | 2026-08-19 | Y |
| 418 | Franklinton - Washington St | LA | 2 | 2026-08-20 | Y |
| 150 | Dothan - Ross Clark Cir | AL | 2 | 2026-08-24 | Y |
| 212 | Biloxi - Pass Rd | MS | 2 | 2026-08-25 | Y |
| 107 | Mobile - Moffett Rd | AL | 2 | 2026-08-26 | Y |
| 132 | Brewton - Douglas Ave | AL | 2 | 2026-08-31 | N |
| 138 | Citronelle - State St | AL | 2 | 2026-09-01 | Y |
| 409 | Hammond - Thomas St | LA | 2 | 2026-09-02 | N |
| 123 | Gulf Shores - Fort Morgan Rd | AL | 3 | 2026-09-08 | N |
| 109 | Saraland - Hwy 43 | AL | 3 | 2026-09-09 | Y |
| 324 | DeFuniak Springs - Hwy 331 | FL | 3 | 2026-09-14 | Y |
| 156 | Semmes - Moffett Rd | AL | 3 | 2026-09-15 | Y |
| 315 | Crestview - Ferdon Blvd | FL | 3 | 2026-09-16 | Y |
| 209 | Ocean Springs - Bienville Blvd | MS | 3 | 2026-09-17 | Y |
| 126 | Bay Minette - Hand Ave | AL | 3 | 2026-09-22 | Y |
| 318 | Fort Walton Beach - Beal Pkwy | FL | 3 | 2026-09-23 | Y |
| 227 | Hattiesburg - Hardy St | MS | 3 | 2026-09-24 | N |
| 303 | Pensacola - Ninth Ave | FL | 3 | 2026-09-28 | N |
| 330 | Panama City - 23rd St | FL | 3 | 2026-09-30 | Y |
| 118 | Fairhope - Greeno Rd | AL | 3 | 2026-10-01 | Y |
| 203 | Pascagoula - Market St | MS | 4 | 2026-10-05 | Y |
| 112 | Theodore - Hwy 90 | AL | 4 | 2026-10-06 | N |
| 321 | Niceville - John Sims Pkwy | FL | 4 | 2026-10-08 | Y |
| 135 | Jackson - College Ave | AL | 4 | 2026-10-12 | Y |
| 104 | Mobile - Government St | AL | 4 | 2026-10-13 | Y |
| 144 | Andalusia - Three Notch St | AL | 4 | 2026-10-14 | N |
| 312 | Milton - Caroline St | FL | 4 | 2026-10-19 | Y |
| 403 | Slidell - Gause Blvd | LA | 4 | 2026-10-20 | Y |
| 215 | Gulfport - Cowan Rd | MS | 4 | 2026-10-21 | Y |
| 236 | Waynesboro - Azalea Dr | MS | 4 | 2026-10-22 | Y |
| 327 | Marianna - Lafayette St | FL | 4 | 2026-10-27 | Y |
| 412 | Bogalusa - Columbia St | LA | 4 | 2026-10-28 | N |

**Sheet: Waves**

| Wave | Stores | Dock date (all kit received, Theodore staging) | First cutover | Last cutover |
|---|---|---|---|---|
| 1 | 11 | 2026-06-26 | 2026-07-13 | 2026-08-05 |
| 2 | 13 | 2026-07-27 | 2026-08-10 | 2026-09-02 |
| 3 | 12 | 2026-08-24 | 2026-09-08 | 2026-10-01 |
| 4 | 12 | 2026-09-21 | 2026-10-05 | 2026-10-28 |
| Dock dates allow ten working days to image, label and kit by store. A wave is not started until everything for that wave is on the dock. |   |   |   |   |
| Cutover nights are agreed with district managers and the overnight stocking crews. They do not move. |   |   |   |   |
| Holiday freeze: no network change in any store from Mon 2 Nov 2026 to Mon 4 Jan 2027. |   |   |   |   |
| Existing KX2900 switches reach manufacturer end of support on 31 Dec 2026. |   |   |   |   |

## Phase2\_Endpoints\_by\_Closet.csv

[Open the file](inputs/Phase2_Endpoints_by_Closet.csv) · CSV table, 61 KB

| closet\_id | store | closet | device\_code | qty | survey\_date |
|---|---|---|---|---|---|
| 0104-MDF | 104 | MDF | CAM-FX | 12 | 2026-04-10 |
| 0104-MDF | 104 | MDF | DOOR | 2 | 2026-04-10 |
| 0104-MDF | 104 | MDF | PHONE | 10 | 2026-04-10 |
| 0104-MDF | 104 | MDF | WKS | 9 | 2026-04-10 |
| 0104-MDF | 104 | MDF | POS | 7 | 2026-04-10 |
| 0104-MDF | 104 | MDF | PTZ-OUT | 1 | 2026-04-10 |
| 0104-MDF | 104 | MDF | REFR | 1 | 2026-04-10 |
| 0104-MDF | 104 | MDF | PRN | 2 | 2026-04-10 |
| 0104-MDF | 104 | MDF | WAN | 2 | 2026-04-10 |
| 0104-MDF | 104 | MDF | SCO | 8 | 2026-04-10 |
| 0104-MDF | 104 | MDF | ESL-GW | 3 | 2026-04-10 |
| 0104-MDF | 104 | MDF | SRV | 2 | 2026-04-10 |
| 0104-MDF | 104 | MDF | CAM-MS | 2 | 2026-04-10 |
| 0104-MDF | 104 | MDF | SIGN | 1 | 2026-04-10 |
| 0104-MDF | 104 | MDF | PIN | 7 | 2026-04-10 |
| 0104-MDF | 104 | MDF | AP-W7 | 6 | 2026-04-10 |
| 0104-IDF1 | 104 | IDF1 | REFR | 5 | 2026-04-10 |
| 0104-IDF1 | 104 | IDF1 | PRN | 1 | 2026-04-10 |
| 0104-IDF1 | 104 | IDF1 | PHONE | 3 | 2026-04-10 |
| 0104-IDF1 | 104 | IDF1 | CAM-MS | 1 | 2026-04-10 |
| 0104-IDF1 | 104 | IDF1 | SCALE | 6 | 2026-04-10 |
| 0104-IDF1 | 104 | IDF1 | DOOR | 2 | 2026-04-10 |
| 0104-IDF1 | 104 | IDF1 | WKS | 1 | 2026-04-10 |
| 0104-IDF1 | 104 | IDF1 | AP-W7 | 4 | 2026-04-10 |
| 0104-IDF1 | 104 | IDF1 | SIGN | 2 | 2026-04-10 |
| 0104-IDF1 | 104 | IDF1 | CAM-FX | 11 | 2026-04-10 |
| 0104-IDF1 | 104 | IDF1 | ESL-GW | 1 | 2026-04-10 |
| 0104-IDF2 | 104 | IDF2 | WKS | 1 | 2026-04-10 |
| 0104-IDF2 | 104 | IDF2 | ESL-GW | 1 | 2026-04-10 |
| 0104-IDF2 | 104 | IDF2 | PRN | 1 | 2026-04-10 |
| 0104-IDF2 | 104 | IDF2 | REFR | 2 | 2026-04-10 |
| 0104-IDF2 | 104 | IDF2 | PHONE | 3 | 2026-04-10 |
| 0104-IDF2 | 104 | IDF2 | CAM-FX | 5 | 2026-04-10 |
| 0107-MDF | 107 | MDF | SCO | 10 | 2026-03-09 |
| 0107-MDF | 107 | MDF | POS | 8 | 2026-03-09 |
| 0107-MDF | 107 | MDF | REFR | 4 | 2026-03-09 |
| 0107-MDF | 107 | MDF | AP-W7 | 7 | 2026-03-09 |
| 0107-MDF | 107 | MDF | ESL-GW | 3 | 2026-03-09 |
| 0107-MDF | 107 | MDF | WKS | 5 | 2026-03-09 |
| 0107-MDF | 107 | MDF | CAM-FX | 17 | 2026-03-09 |
| 0107-MDF | 107 | MDF | PHONE | 10 | 2026-03-09 |
| 0107-MDF | 107 | MDF | DOOR | 1 | 2026-03-09 |
| 0107-MDF | 107 | MDF | PRN | 4 | 2026-03-09 |
| 0107-MDF | 107 | MDF | WAN | 2 | 2026-03-09 |
| 0107-MDF | 107 | MDF | SRV | 2 | 2026-03-09 |
| 0107-MDF | 107 | MDF | CAM-MS | 2 | 2026-03-09 |
| 0107-MDF | 107 | MDF | PTZ-OUT | 2 | 2026-03-09 |
| 0107-MDF | 107 | MDF | PIN | 8 | 2026-03-09 |
| 0107-IDF1 | 107 | IDF1 | CAM-MS | 1 | 2026-03-09 |
| 0107-IDF1 | 107 | IDF1 | PHONE | 5 | 2026-03-09 |
| 0107-IDF1 | 107 | IDF1 | REFR | 2 | 2026-03-09 |
| 0107-IDF1 | 107 | IDF1 | CAM-FX | 9 | 2026-03-09 |
| 0107-IDF1 | 107 | IDF1 | SCALE | 4 | 2026-03-09 |
| 0107-IDF1 | 107 | IDF1 | PRN | 2 | 2026-03-09 |
| 0107-IDF1 | 107 | IDF1 | SIGN | 4 | 2026-03-09 |
| 0107-IDF1 | 107 | IDF1 | WKS | 5 | 2026-03-09 |
| 0107-IDF1 | 107 | IDF1 | AP-W7 | 4 | 2026-03-09 |
| 0107-IDF1 | 107 | IDF1 | ESL-GW | 2 | 2026-03-09 |
| 0107-IDF2 | 107 | IDF2 | REFR | 2 | 2026-03-09 |

… (1,596 more rows in the original file)

## Pilot\_power\_readings\_M\_Evans.eml

[Open the file](inputs/Pilot_power_readings_M_Evans.eml) · email, 2 KB

```
From: Marcus Evans <marcus.evans@rusktillmanfoods.com>
To: Store Technology Infrastructure <store-infra@rusktillmanfoods.com>
Cc: Christian Okafor <christian.okafor@rusktillmanfoods.com>
Date: Thu, 30 Apr 2026 16:42:07 -0500
Subject: Pilot stores 101 and 110 - power readings, and supplies for Phase 2

Pilot numbers as promised. Both stores have been on KX4300 since February.
Readings are the peak from "show power inline" over 30 days, deli and
pharmacy open, cameras on IR at night.

Closet      Chassis             Supplies          Ports up  Peak W  Budget W
0101-MDF    KX4348U + KX4348P   1 x PS-715 each         61     248       825
0101-IDF1   KX4348U             1 x PS-715              33     139       390
0110-MDF    KX4348U + KX4348P   1 x PS-715 each         68     287       825
0110-IDF1   KX4348U             1 x PS-715              37     158       390
0110-IDF2   KX4324P             1 x PS-715              17      61       445

Nothing got above 41% of budget. The 1100s cost about $190 more than
the 715s and most closets would need two. My recommendation is one PS-715
per chassis everywhere in Phase 2, MDFs included, and put the money into
spares. Christian used that for the RFQ quantities except he kept two in
the MDF.

The pilot closets are small ones and only had about half the new APs hung,
the rest go up with the next ceiling crew. The old phones and cameras were
moved over as they were.

One item still open at 110. After the power blip on 19 March the MDF came
back with two cameras and an AP dark. Log had POE-4-DENY on those ports. I
moved a few phones to the other switch and they came up. Have not seen it
since.

Both pilot stores are finished and are not in the Phase 2 list.

Marcus
Field Engineering
251-555-0119
```

## Quote\_Calloway\_CDS-Q-118834.pdf

[Open the file](inputs/Quote_Calloway_CDS-Q-118834.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Calloway Data Supply   CDS-Q-118834   RFQ 26-0417
Page 1
Calloway Data Supply
1180 Ridgeline Parkway, Suite 400, Birmingham, AL 35244  |  205-555-0142  |  Kestrane Select partner
Quotation CDS-Q-118834    Date: 6 May 2026    Valid to: 30 June 2026
To: Rusk-Tillman Food Stores, Inc., Strategic Sourcing, attn. Cheryl Watkins
Your reference: RFQ 26-0417, Store LAN Refresh Phase 2
Account manager: Amy Turner
Part
Description
Qty
Unit
Extended
KX4324P
KX4300 24-port 1G PoE+, 4x SFP+
25
$1,984.00
$49,600.00
KX4324U
KX4300 24-port, 16x 1G PoE+ / 8x multigig bt, 4x SFP+
Unit price
only
$3,392.00
-
KX4348P
KX4300 48-port 1G PoE+, 4x SFP+
53
$3,268.00
$173,204.00
KX4348U
KX4300 48-port, 36x 1G PoE+ / 12x multigig bt, 4x SFP+
124
$5,416.00
$671,584.00
PS-715
715 W AC supply
298
$318.00
$94,764.00
PS-1100
1100 W AC supply
Unit price
only
$506.00
-
CAB-STK1
StackLink cable, 1 m (each)
Unit price
only
$74.00
-
SFP-10G-SR
10GBASE-SR SFP+, LC
416
$148.00
$61,568.00
SFP-10G-LRM
10GBASE-LRM SFP+, LC
Unit price
only
$284.00
-
SFP-10G-LR
10GBASE-LR SFP+, LC
Unit price
only
$396.00
-
SFP-1G-SX
1000BASE-SX SFP, LC
Unit price
only
$88.00
-
Part
Description
Qty
Unit
Extended
SUP5-NBD-KX4324P
5 yr NBD advance replacement
25
$405.00
$10,125.00
SUP5-NBD-KX4324U
5 yr NBD advance replacement
Unit price
only
$655.00
-
SUP5-NBD-KX4348P
5 yr NBD advance replacement
53
$640.00
$33,920.00
SUP5-NBD-KX4348U
5 yr NBD advance replacement
124
$980.00
$121,520.00
Summary
Amount
Equipment
$1,050,720.00
Support, five years prepaid
$165,565.00
Freight, prepaid and added, 1.5% of equipment
$15,760.80
Quotation total
$1,232,045.80

--- page 2 of 2 ---
Calloway Data Supply   CDS-Q-118834   RFQ 26-0417
Page 2
1. Volume pricing
Chassis prices on page 1 are at the 200+ level, from the 202 chassis in the RFQ. The level is set by the number of
chassis on one purchase order, whatever the mix of models. Scheduled deliveries on the same order count. Supplies,
cables, optics and support are the same at every level. Orders later reduced below a level are re-invoiced at the level
reached.
Model
200+ chassis
140-199 chassis
75-139 chassis
Under 75 chassis
KX4324P
$1,984.00
$2,044.00
$2,143.00
$2,262.00
KX4324U
$3,392.00
$3,494.00
$3,663.00
$3,867.00
KX4348P
$3,268.00
$3,366.00
$3,529.00
$3,726.00
KX4348U
$5,416.00
$5,578.00
$5,849.00
$6,174.00
2. Delivery
Weeks from receipt of purchase order to your Theodore dock. Kestrane builds to order; we hold no stock of this series.
Item
Weeks
KX4324P, KX4348P
6
KX4324U, KX4348U
9
PS-715, PS-1100
6
Optics and StackLink cables
4
3. Support alternative
Three-year NBD contracts can be substituted line for line at: KX4324P $260.00, KX4324U $420.00, KX4348P
$410.00, KX4348U $625.00. Support is prepaid with the equipment.
4. Terms
FOB origin, freight prepaid and added at 1.5% of equipment value. Net 45. No charge for holding scheduled deliveries
up to 180 days from order. Returns within 30 days, unopened, 20% restocking. Prices exclude sales and use tax;
direct pay permit accepted.
Amy Turner, Account Manager
```

## Quote\_GulfMeridian\_26-5093.pdf

[Open the file](inputs/Quote_GulfMeridian_26-5093.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Gulf Meridian Network Supply   Quote 26-5093
Page 1
Gulf Meridian Network Supply
2205 Halls Mill Crossing, Mobile, AL 36606  |  251-555-0177  |  Kestrane Select partner, stocking
Quote 26-5093, 7 May 2026, good through 30 June 2026
Rusk-Tillman Food Stores, Inc., RFQ 26-0417. Priced to the schedule issued by C. Watkins.
Sales contact: Nicole Perry
Part
Description
Qty
Unit
Extended
KX4324P
KX4300 24-port 1G PoE+, 4x SFP+
25
$2,268.00
$56,700.00
KX4324U
KX4300 24-port, 16x 1G PoE+ / 8x multigig bt, 4x
SFP+
Unit price
only
$3,885.00
-
KX4348P
KX4300 48-port 1G PoE+, 4x SFP+
53
$3,742.00
$198,326.00
KX4348U
KX4300 48-port, 36x 1G PoE+ / 12x multigig bt, 4x
SFP+
124
$6,195.00
$768,180.00
PS-715
715 W AC supply
298
$345.00
$102,810.00
PS-1100
1100 W AC supply
Unit price
only
$548.00
-
CAB-STK1
StackLink cable, 1 m (each)
Unit price
only
$82.00
-
SFP-10G-SR
10GBASE-SR SFP+, LC
416
$171.00
$71,136.00
SFP-10G-LRM
10GBASE-LRM SFP+, LC
Unit price
only
$322.00
-
SFP-10G-LR
10GBASE-LR SFP+, LC
Unit price
only
$448.00
-
SFP-1G-SX
1000BASE-SX SFP, LC
Unit price
only
$104.00
-
SUP5-NBD-KX4324P
5 yr NBD advance replacement
25
$430.00
$10,750.00
SUP5-NBD-KX4324U
5 yr NBD advance replacement
Unit price
only
$690.00
-
SUP5-NBD-KX4348P
5 yr NBD advance replacement
53
$675.00
$35,775.00
SUP5-NBD-KX4348U
5 yr NBD advance replacement
124
$1,030.00
$127,720.00
Equipment
$1,197,152.00
Support
$174,245.00
Sales tax, City of Mobile 10%, equipment
$119,715.20
Freight to Theodore
Included
Total
$1,491,112.20

--- page 2 of 2 ---
Gulf Meridian Network Supply   Quote 26-5093
Page 2
Stock and delivery
We stock KX4300 in Mobile. The quantities below are set aside against this quote until close of business Friday 5
June 2026 and go back to general stock after that. Stock items reach your dock three weeks after we receive the
order, which includes a 48-hour burn-in. Anything beyond the stock quantity is ordered from Kestrane for you and
reaches your dock in the weeks shown.
Part
Set aside for this quote
Weeks beyond stock
KX4324P
10
7
KX4324U
30
7
KX4348P
36
7
KX4348U
24
7
PS-715
120
7
PS-1100
80
7
CAB-STK1
120
4
SFP-10G-SR
120
5
SFP-10G-LRM
90
5
SFP-10G-LR
40
5
SFP-1G-SX
20
5
Notes
1. Unit prices hold for any quantity on this schedule, up or down, and for split deliveries.
2. FOB destination, freight included, our truck for stock items.
3. If you buy under a direct pay permit, send a copy and the tax line comes off.
4. Net 30.
5. Returns: unopened, 45 days, 15%.
Nicole Perry
```

## Quote\_Norvale\_NSG-2026-77120.xlsx

[Open the file](inputs/Quote_Norvale_NSG-2026-77120.xlsx) · Excel workbook, 9 KB

**Sheet: Quote**

| Norvale Systems Group |   |   |   |   |
|---|---|---|---|---|
| Proposal NSG-2026-77120    Rev B    8 May 2026    Valid 60 days |   |   |   |   |
| Customer: Rusk-Tillman Food Stores, Inc.    Ref: RFQ 26-0417 |   |   |   |   |
| Prepared by: Retail accounts desk, Charlotte NC    Kestrane Select partner |   |   |   |   |
| Part | Description | Qty | Unit price | Extended |
| KX4324P | KX4300 24-port 1G PoE+, 4x SFP+ | 25 | 1886 | 47150 |
| KX4324U | KX4300 24-port, 16x 1G PoE+ / 8x multigig bt, 4x SFP+ | 0 | 3224 | 0 |
| KX4348P | KX4300 48-port 1G PoE+, 4x SFP+ | 53 | 3106 | 164618 |
| KX4348U | KX4300 48-port, 36x 1G PoE+ / 12x multigig bt, 4x SFP+ | 124 | 5146 | 638104 |
| PS-715 | 715 W AC supply | 298 | 296 | 88208 |
| PS-1100 | 1100 W AC supply | 0 | 470 | 0 |
| CAB-STK1 | StackLink cable, 1 m (each) | 0 | 68 | 0 |
| SFP-10G-SR | 10GBASE-SR SFP+, LC | 416 | 139 | 57824 |
| SFP-10G-LRM | 10GBASE-LRM SFP+, LC | 0 | 266 | 0 |
| SFP-10G-LR | 10GBASE-LR SFP+, LC | 0 | 372 | 0 |
| SFP-1G-SX | 1000BASE-SX SFP, LC | 0 | 82 | 0 |
| SUP3-NBD-KX4324P | 3 yr NBD advance replacement | 25 | 262 | 6550 |
| SUP3-NBD-KX4324U | 3 yr NBD advance replacement | 0 | 424 | 0 |
| SUP3-NBD-KX4348P | 3 yr NBD advance replacement | 53 | 414 | 21942 |
| SUP3-NBD-KX4348U | 3 yr NBD advance replacement | 124 | 634 | 78616 |
|   | Subtotal |   |   | 1103012 |
|   | KX2900 trade-in credit, 200 units at \$45 |   |   | -9000 |
|   | PROPOSAL TOTAL |   |   | 1094012 |
| See Terms tab. Qty 0 lines are priced as alternates. |   |   |   |   |

**Sheet: Volume levels**

| Model | 200+ chassis | 120-199 chassis | 60-119 chassis | Under 60 chassis |
|---|---|---|---|---|
| KX4324P | 1886 | 1943 | 2018 | 2112 |
| KX4324U | 3224 | 3321 | 3450 | 3611 |
| KX4348P | 3106 | 3199 | 3323 | 3479 |
| KX4348U | 5146 | 5300 | 5506 | 5764 |
| Quote tab uses the 200+ level. Level follows the chassis count on the purchase order, deliveries may be scheduled. Other lines do not change with volume. |   |   |   |   |

**Sheet: Support yr 4-5**

| Part | Description | Unit price |
|---|---|---|
| SUPX2-NBD-KX4324P | Extends SUP3-NBD to five years, bought with the chassis | 188 |
| SUPX2-NBD-KX4324U | Extends SUP3-NBD to five years, bought with the chassis | 304 |
| SUPX2-NBD-KX4348P | Extends SUP3-NBD to five years, bought with the chassis | 298 |
| SUPX2-NBD-KX4348U | Extends SUP3-NBD to five years, bought with the chassis | 454 |

**Sheet: Terms**

- 1. Delivery, weeks from order to Theodore AL: KX4324P and KX4348P 10; KX4324U and KX4348U 14; power supplies 8; optics and StackLink cables 5. No stock held.
- 2. FOB origin. Freight is billed at actual; use 2.2% of equipment value for budgeting. Not in the proposal total.
- 3. Trade-in credit is issued after return of the old unit in working order to our Charlotte depot within 90 days of the purchase order date. Return freight by customer.
- 4. Net 30. Sales and use tax not included.
- 5. Unopened returns within 30 days, 25% restocking.
- 6. Support contracts are registered with Kestrane on shipment.

## RFQ\_26-0417\_Pricing\_Schedule.xlsx

[Open the file](inputs/RFQ_26-0417_Pricing_Schedule.xlsx) · Excel workbook, 6 KB

**Sheet: RFQ 26-0417**

| RFQ 26-0417  Store LAN Refresh Phase 2  Pricing schedule |   |   |   |   |
|---|---|---|---|---|
| Issued 17 Apr 2026 by Strategic Sourcing (C. Watkins). Quantities: C. Okafor, planning estimate, 48 stores. |   |   |   |   |
| Quantities are for pricing only. Final quantities will be set on the purchase order. Bidders are to price every line, including lines with no quantity. |   |   |   |   |
| Line | Part | Description | Estimated qty | Basis of estimate |
| 1 | KX4324P | KX4300 24-port 1G PoE+, 4x SFP+ | 25 | One per fuel kiosk |
| 2 | KX4324U | KX4300 24-port, 16x 1G PoE+ / 8x multigig bt, 4x SFP+ |   | Unit price only |
| 3 | KX4348P | KX4300 48-port 1G PoE+, 4x SFP+ | 53 | Balance, one chassis per 48 devices |
| 4 | KX4348U | KX4300 48-port, 36x 1G PoE+ / 12x multigig bt, 4x SFP+ | 124 | One per closet with APs |
| 5 | PS-715 | 715 W AC supply | 298 | One per chassis, two in the MDF |
| 6 | PS-1100 | 1100 W AC supply |   | Unit price only |
| 7 | CAB-STK1 | StackLink cable, 1 m (each) |   | Unit price only |
| 8 | SFP-10G-SR | 10GBASE-SR SFP+, LC | 416 | Four per IDF and kiosk |
| 9 | SFP-10G-LRM | 10GBASE-LRM SFP+, LC |   | Unit price only |
| 10 | SFP-10G-LR | 10GBASE-LR SFP+, LC |   | Unit price only |
| 11 | SFP-1G-SX | 1000BASE-SX SFP, LC |   | Unit price only |
| 12 | SUP5-NBD-KX4324P | Five-year NBD advance replacement | 25 | One per chassis |
| 13 | SUP5-NBD-KX4324U | Five-year NBD advance replacement |   | Unit price only |
| 14 | SUP5-NBD-KX4348P | Five-year NBD advance replacement | 53 | One per chassis |
| 15 | SUP5-NBD-KX4348U | Five-year NBD advance replacement | 124 | One per chassis |

## STD-NET-014\_Store\_LAN\_Standard.docx

[Open the file](inputs/STD-NET-014_Store_LAN_Standard.docx) · Word document, 38 KB

Issue 6, effective 2 February 2026. Owner: Network Engineering (C. Okafor). Approved: T. Dubois.

"Shall" is a requirement. A departure needs a signed exception from the VP, Infrastructure before the order is placed. "Should" is a target. A departure is stated, with the reason, in the purchase memo.

#### 1. Platform

1.1 Store access switches shall be Kestrane KX4300. All four models are approved.

1.2 Each closet shall use the fewest chassis that satisfy sections 2 to 4. Where more than one combination does so with the same number of chassis, the one with the lowest cost of chassis, supplies and support shall be used.

1.3 The supply arrangement shall be the same in every chassis of a closet, so that a technician can swap any supply for any other.

#### 2. Ports

2.1 Installed access ports shall be at least 1.20 times the devices counted in the survey. The allowance applies to the closet total, not to each port type.

2.2 Every device shall be on a port that supports its full data rate and its full PoE type. Device requirements are in Table 1.

2.3 The MDF shall have at least two chassis. An IDF, including a fuel kiosk, may have one.

#### 3. Power over Ethernet

3.1 The PoE budget shall be at least 1.20 times the power the switch reserves for the surveyed devices.

3.2 In an MDF, clause 3.1 shall still be met after the loss of any one power supply in each chassis. Every MDF chassis therefore has two supplies.

3.3 In an IDF, clause 3.1 is met with all fitted supplies running. Two supplies are fitted only where the budget needs them.

Table 1. Approved store devices. Power figures are from the device makers.

| **Code** | **Device**                            | **Port**       | **PoE type**   | **Class** | **Max. draw at device, W** |
|----------|---------------------------------------|----------------|----------------|-----------|----------------------------|
| AP-W7    | Wi-Fi 7 access point, tri-radio       | 2.5/5GBASE-T   | 802.3bt Type 3 | 5         | 38.3                       |
| PTZ-OUT  | Parking-lot PTZ camera with heater    | 1000BASE-T     | 802.3bt Type 3 | 6         | 50.2                       |
| CAM-MS   | Multi-sensor camera, 4-lens           | 1000BASE-T     | 802.3at Type 2 | 4         | 24.1                       |
| CAM-FX   | Fixed dome camera                     | 100/1000BASE-T | 802.3af        | 3         | 11.8                       |
| SIGN     | Deli / pharmacy signage player        | 1000BASE-T     | 802.3at Type 2 | 4         | 22.6                       |
| DOOR     | Door access controller, 2-reader      | 100BASE-TX     | 802.3at Type 2 | 4         | 23.8                       |
| ESL-GW   | Electronic shelf label gateway        | 100/1000BASE-T | 802.3af        | 3         | 11.2                       |
| PHONE    | IP desk / wall phone                  | 1000BASE-T     | 802.3af        | 2         | 5.9                        |
| POS      | Staffed lane terminal                 | 1000BASE-T     | none           | \-        | \-                         |
| SCO      | Self-checkout station                 | 1000BASE-T     | none           | \-        | \-                         |
| PIN      | Payment terminal, wired               | 100BASE-TX     | none           | \-        | \-                         |
| SCALE    | Deli / produce scale-printer          | 100BASE-TX     | none           | \-        | \-                         |
| WKS      | Office / back-room workstation        | 1000BASE-T     | none           | \-        | \-                         |
| PRN      | Network printer                       | 1000BASE-T     | none           | \-        | \-                         |
| REFR     | Refrigeration / HVAC controller       | 100BASE-TX     | none           | \-        | \-                         |
| PUMP     | Fuel dispenser controller             | 100BASE-TX     | none           | \-        | \-                         |
| WAN      | SD-WAN appliance LAN handoff (copper) | 1000BASE-T     | none           | \-        | \-                         |
| SRV      | Store server / NVR                    | 1000BASE-T     | none           | \-        | \-                         |

#### 4. Uplinks and stacking

4.1 Every IDF shall have two fibre uplinks to the MDF, landed on different MDF stack members.

4.2 Uplinks shall run at 10 Gb/s on the installed fibre. Where the installed fibre cannot carry 10 Gb/s over the surveyed length, both uplinks shall run at 1 Gb/s on that fibre and the closet is listed as an exception in the purchase memo. New fibre is not bought under equipment orders.

4.3 Optics shall be Kestrane parts and shall be within the IEEE 802.3 operating distance for the fibre grade.

4.4 Closets with more than one chassis shall be stacked as a closed ring.

#### 5. Support and spares

5.1 Every chassis, spares included, shall carry five years of next-business-day advance replacement, bought with the chassis.

5.2 A spare pool should be bought with each phase at 10 percent of installed chassis, by model, rounded up. Each spare carries two PS-1100 supplies and one StackLink cable so that it is ready to ship. Spares are landed no later than the dock date of the last wave.

5.3 Patch cords, spare optics and rack hardware are held in van stock and are not bought with a phase.

## Store\_Development\_Calendar\_2026-05.docx

[Open the file](inputs/Store_Development_Calendar_2026-05.docx) · Word document, 38 KB

Issue 2026-05, 4 May 2026. Prepared by Ingrid Garrett, Store Development. Openings, closings, moves, sales and remodels through June 2027. Distribution: Operations, Finance, Facilities, HR. Confidential until announced.

| **Store** | **Location**                | **Type**     | **Date**                           | **Remarks**                                                                                                                                              |
|-----------|-----------------------------|--------------|------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|
| 101       | Mobile - Dauphin St         | Remodel      | Complete 20 Mar 2026               | Closed out. Punch list done.                                                                                                                             |
| 118       | Fairhope - Greeno Rd        | Remodel      | 11 Jan - 26 Mar 2027               | Sales floor decor and refrigerated cases. Cash office, closets and low voltage not touched.                                                              |
| 120       | Spanish Fort - Hwy 31       | New store    | Opens 14 Oct 2026                  | Shell complete. Low voltage in project budget CIP-2218.                                                                                                  |
| 126       | Bay Minette - Hand Ave      | Sale         | Closes 2 Oct 2026                  | Sold to Stovall Brothers Markets, agreement signed 22 Apr. Sold as a going store; all fixtures and equipment in the building go to the buyer at closing. |
| 133       | Evergreen - Liberty Hill Dr | Closed       | 28 Feb 2026                        | Lease surrendered.                                                                                                                                       |
| 144       | Andalusia - Three Notch St  | Remodel      | Sep 2026, two weeks                | Pharmacy counter refresh, night work. No change to layout.                                                                                               |
| 160       | Ozark - Hwy 231             | Closing      | Last day 18 Jul 2026               | Associates offered transfers to 147 and 150.                                                                                                             |
| 206       | Moss Point - Main St        | Facilities   | Jul 2026                           | Roof replacement over receiving. Store trades throughout.                                                                                                |
| 215       | Gulfport - Cowan Rd         | Relocation   | New building opens Sat 16 Jan 2027 | Moves to Cowan-Lorraine Crossing; old store closes the night before. New building LAN and cabling are in project budget CIP-2231.                        |
| 227       | Hattiesburg - Hardy St      | Lease        | Renewed to 2036                    | Executed 9 Mar 2026.                                                                                                                                     |
| 242       | McComb - Delaware Ave       | Closing      | Last day 30 May 2026               | Liquidator on site.                                                                                                                                      |
| 306       | Pensacola - Mobile Hwy      | Closing      | Last day Sat 29 Aug 2026           | Lease not renewed. Building returned broom-clean 15 Sep. Announcement to associates 1 Jun.                                                               |
| 312       | Milton - Caroline St        | Remodel      | Feb - Apr 2027                     | Deli and bakery. Scope not final.                                                                                                                        |
| 324       | DeFuniak Springs - Hwy 331  | Fuel         | Summer 2027                        | Canopy repaint and dispenser swap.                                                                                                                       |
| 333       | Apalachicola - Ave E        | Closing      | Last day 26 Sep 2026               | Lease end.                                                                                                                                               |
| 403       | Slidell - Gause Blvd        | Lease        | Renewed to 2033                    | Executed 2 Feb 2026.                                                                                                                                     |
| 412       | Bogalusa - Columbia St      | Under review | Option notice due 30 Nov 2026      | Sales below plan. Lease runs to 31 May 2027, with a five-year option. No decision; on the agenda for the November real estate committee.                 |
| 421       | Gonzales - Burnside Ave     | New store    | Opens spring 2027                  | Site plan in review.                                                                                                                                     |
