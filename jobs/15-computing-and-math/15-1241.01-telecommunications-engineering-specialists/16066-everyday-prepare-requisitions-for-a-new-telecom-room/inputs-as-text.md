# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Form\_PR-3\_Purchase\_Requisition.xlsx

[Open the file](inputs/Form_PR-3_Purchase_Requisition.xlsx) · Excel workbook, 11 KB

**Sheet: PR-3**

| Pogue Run Cold Storage, Inc. |   |   |   |   |   |   |   | Form PR-3, rev. 1/2026 |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| PURCHASE REQUISITION |   |   |   |   |   |   |   | Requisition no. |   |   |
|   |   |   |   |   |   |   |   | (assigned by Purchasing) |   |   |
| Requested by |   |   |   | Agreement no. |   |   |   |   |   |   |
| Department |   |   |   | Project no. |   |   |   |   |   |   |
| Date |   |   |   | Deliver to |   |   |   |   |   |   |
| Supplier |   |   |   | Attention |   |   |   |   |   |   |
| Supplier address |   |   |   | Source of price |   |   |   |   |   |   |
| Purpose / justification |   |   |   |   |   |   |   |   |   |   |
| Line | Supplier item no. | Description | Qty | UOM | Unit price | Extended | Taxable (Y/N) | Account | Project | Required by |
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
| 25 |   |   |   |   |   |   |   |   |   |   |
| 26 |   |   |   |   |   |   |   |   |   |   |
| 27 |   |   |   |   |   |   |   |   |   |   |
| 28 |   |   |   |   |   |   |   |   |   |   |
| 29 |   |   |   |   |   |   |   |   |   |   |
| 30 |   |   |   |   |   |   |   |   |   |   |
| Budget before this requisition |   |   | Taxable goods |   |   | 0 |   |   |   |   |
| This requisition |   | 0 | Non-taxable items |   |   | 0 |   |   |   |   |
| Budget after |   |   | Freight |   |   |   |   |   |   |   |
|   |   |   | Sales tax, 7% |   |   | 0 |   |   |   |   |
|   |   |   | REQUISITION TOTAL |   |   | 0 |   |   |   |   |
| Approvals required (see Purchasing Policy, section 4) |   |   |   |   |   |   |   |   |   |   |
|   | Title | Name | Signature |   |   |   | Date |   |   |   |
| 1 |   |   |   |   |   |   |   |   |   |   |
| 2 |   |   |   |   |   |   |   |   |   |   |
| 3 |   |   |   |   |   |   |   |   |   |   |

**Sheet: PR-3A**

| Pogue Run Cold Storage, Inc. |   |   |   |   |   | Form PR-3A, rev. 1/2026 |   |   |
|---|---|---|---|---|---|---|---|---|
| QUANTITY WORKSHEET (attach to PR-3) |   |   |   |   |   |   |   |   |
| Project no. |   |   | Prepared by |   |   | Date |   |   |
| Supplier item no. | Description | Basis of quantity (count, calculation, document) | Required | Stock applied | Net needed | Order UOM | Qty to order | Requisition (supplier) |

## IDF-C2\_Design\_Notes\_RevB.docx

[Open the file](inputs/IDF-C2_Design_Notes_RevB.docx) · Word document, 39 KB

Building C Dock Office, Project 26-C-07  
Rev B, October 30, 2026. Prepared by Dylan Hansen, Network Engineer.

#### 1. Scope

IDF-C2 is a new telecom room (C209) serving the Building C dock office, the refrigerated dock and the freezer. It carries data, voice, wireless for the handheld scanners, cameras and door control. The outlet schedule, Rev B, lists every outlet. Our own technicians install everything in these notes except the items in section 8.

The dock is held at 35 °F and the freezer at -10 °F. The office ceiling is a return-air plenum, and the dock route passes through it.

#### 2. Horizontal cabling

| **Where**                                         | **Cable**                                           |
|---------------------------------------------------|-----------------------------------------------------|
| Office and dock: all outlets except access points | Cat 6 U/UTP, plenum, blue                           |
| Office and dock: access points                    | Cat 6A U/UTP, plenum, yellow                        |
| Freezer: all outlets                              | Cat 6A, jacket rated for freezer temperature, black |

- Add to each measured run: 10 ft at the rack, plus 1 ft at a faceplate or surface box, or a 10 ft service loop at an access point, camera or door controller.

- Add 10% for waste to each cable type's total, then go up to full 1,000 ft boxes or reels.

- Wall, wall-phone and dock-station outlets end on Cat 6 blue jacks. Access points, cameras and door controllers end in a field-termination plug that goes straight into the device.

- Dock stations are washed down, so their boxes are gasketed.

- Label every cable at both ends with a self-laminating label.

- J-hooks, 2 in, at 5 ft centers where there is no tray: office corridor, 90 ft, and dock north wall, 210 ft.

- Hook-and-loop ties: two 75 ft rolls for the job.

#### 3. Patching

Every cable is terminated and patched to a live switch port.

| **Cord**                   | **Quantity rule**                                            |
|----------------------------|--------------------------------------------------------------|
| Rack, 5 ft, Cat 6 blue     | One per data or voice cable (types W2, W1, WP, D2)           |
| Rack, 5 ft, Cat 6 green    | One per camera or door controller                            |
| Rack, 5 ft, Cat 6A yellow  | One per access point                                         |
| Station, 10 ft, Cat 6 blue | One per W2, W1 and D2 outlet. Phones use the cord in the box |

#### 4. Rack elevation

One 4-post open-frame rack, 45U, set to 30 in deep.

| **Position** | **Equipment**                                                        |
|--------------|----------------------------------------------------------------------|
| U45          | Fiber enclosure, LC (installed, by others)                           |
| U44          | Horizontal manager, 1U                                               |
| U42–U43      | Patch panel A, 48-port Cat 6                                         |
| U40–U41      | Horizontal manager, 2U                                               |
| U39          | Access switch 1                                                      |
| U38          | Access switch 2                                                      |
| U36–U37      | Horizontal manager, 2U                                               |
| U34–U35      | Patch panel B, 48-port Cat 6                                         |
| U33          | Patch panel C, 24-port Cat 6A (access points and all freezer cables) |
| U31–U32      | Horizontal manager, 2U                                               |
| U8–U30       | Open                                                                 |
| U7           | Rack PDU, plugged into the UPS                                       |
| U4–U6        | Open                                                                 |
| U2–U3        | UPS                                                                  |
| U1           | Open                                                                 |
| Both sides   | Vertical cable manager, full height, one each side                   |

One rack bonding kit ties the rack to the telecom ground busbar, which is in place.

#### 5. Network and voice equipment

| **Item**                        | **Requirement**                                                                                                                                                                                                            |
|---------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Access switches                 | Two, 48-port gigabit PoE+, stackable, 10G SFP+ uplinks. Cables are split so that each switch carries half of the PoE load. Each switch's PoE budget is to cover its half plus 25% for growth.                              |
| Stacking                        | The two switches form one ring stack.                                                                                                                                                                                      |
| Switch support                  | Next business day, 3 years, both switches.                                                                                                                                                                                 |
| Uplinks                         | Two 10G links, one from each switch, to the core switch in the Building A MDF. Single-mode (OS2) strands are in place and tested, 1,180 ft. The core is also Norvane with open SFP+ ports. Optics are needed at both ends. |
| Fiber cords                     | Per link: at IDF-C2, one LC to LC, 2 m. At the MDF, where the panel is SC, one LC to SC, 5 m.                                                                                                                              |
| Access points, office           | Indoor, Wi-Fi 6E, ceiling grid.                                                                                                                                                                                            |
| Access points, dock and freezer | Industrial, Wi-Fi 6E, rated for freezer temperature, beam-clamp mount. Same model in both areas.                                                                                                                           |
| Antennas, dock                  | Omnidirectional. Every antenna port on the access point is filled.                                                                                                                                                         |
| Antennas, freezer               | One four-element directional patch per access point, aimed down the aisle.                                                                                                                                                 |
| Wireless licenses               | Essentials, 3 years, for every access point.                                                                                                                                                                               |
| Phones                          | Four-line IP phone, desk or wall as scheduled. One conference phone in C205.                                                                                                                                               |
| Voice licenses                  | Standard, one for every phone, including the conference phone.                                                                                                                                                             |

#### 6. Power

The electrician has installed one dedicated 120 V, 20 A circuit at the rack with a NEMA 5-20R receptacle. The UPS plugs into it directly. Design load on the UPS is 1,000 W, and it must hold that load for at least 15 minutes. Fit a network management card. The rack PDU is 120 V, 20 A, 5-20P.

#### 7. Testing

All copper links are certified with the TR-8000: permanent link test for links that end on a jack, and modular plug terminated link (MPTL) test for links that end in a plug. The MPTL test needs the patch cord test adapter at the far end. We do not have one, so please include one with the tool order.

#### 8. By others

- Cameras and door controllers: Security contractor.

- Conduit, floor boxes, firestopping and freezer wall seals: General contractor.

- Ladder tray, plywood, ground busbar, fiber enclosure: in place.

#### 9. Dates

| **Phase** | **Starts**          | **Material**                                                                                                                              | **In storeroom by** |
|-----------|---------------------|-------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
| 1         | Mon., Nov. 30, 2026 | Rack, panels, managers and bonding. Office and dock cable, supports, jacks, plates, plugs, labels and ties. All tools and test gear.      | Tue., Nov. 24       |
| 2         | Wed., Dec. 9, 2026  | Switches, optics, all cords, UPS and PDU, phones, office and dock access points with their antennas and mounts. All licenses and support. | Mon., Dec. 7        |
| 3         | Sat., Dec. 12, 2026 | Freezer cable. Freezer access points with their antennas and mounts.                                                                      | Thu., Dec. 10       |

Keith Marquez, Building C Operations, has cleared the freezer aisles for December 12 and 13. The dock office opens on December 16.

## IDF-C2\_Outlet\_Schedule\_RevB.xlsx

[Open the file](inputs/IDF-C2_Outlet_Schedule_RevB.xlsx) · Excel workbook, 10 KB

**Sheet: Outlets**

| IDF-C2 Outlet Schedule – Building C Dock Office |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Project 26-C-07   \|   Rev B, October 30, 2026   \|   D. Hansen |   |   |   |   |   |   |   |   |   |
| Run is the measured cable route from outlet to the IDF-C2 rack position, in feet, including risers and drops. No slack or waste is included. |   |   |   |   |   |   |   |   |   |
| Outlet | Location | Zone | Type | Cables | Run (ft) | Phone | Powered device | PoE (W) | Remarks |
| C201-01 | C201 Dispatch | Office | W2 | 2 | 62 | Desk | Phone | 7 | Scheduler console |
| C201-02 | C201 Dispatch | Office | W2 | 2 | 66 | Desk | Phone | 7 |   |
| C201-03 | C201 Dispatch | Office | W2 | 2 | 71 | Desk | Phone | 7 |   |
| C201-04 | C201 Dispatch | Office | W2 | 2 | 75 | Desk | Phone | 7 |   |
| C201-05 | C201 Dispatch | Office | W2 | 2 | 80 | Desk | Phone | 7 |   |
| C201-06 | C201 Dispatch | Office | W2 | 2 | 84 | Desk | Phone | 7 |   |
| C201-07 | C201 Dispatch | Office | W2 | 2 | 88 | Desk | Phone | 7 |   |
| C201-08 | C201 Dispatch | Office | W2 | 2 | 93 | Desk | Phone | 7 |   |
| C202-01 | C202 Dock supervisor | Office | W2 | 2 | 48 | Desk | Phone | 7 |   |
| C202-02 | C202 Dock supervisor | Office | W2 | 2 | 54 | Desk | Phone | 7 |   |
| C203-01 | C203 Driver check-in | Office | W2 | 2 | 102 | Desk | Phone | 7 | In counter millwork |
| C203-02 | C203 Driver check-in | Office | W2 | 2 | 108 | Desk | Phone | 7 | In counter millwork |
| C203-03 | C203 Driver check-in | Office | W2 | 2 | 113 | Desk | Phone | 7 |   |
| C204-01 | C204 Break / training | Office | W2 | 2 | 126 |   |   |   | Display, 60 in AFF |
| C204-02 | C204 Break / training | Office | WP | 1 | 118 | Wall | Phone | 7 |   |
| C204-03 | C204 Break / training | Office | – | 0 |   |   |   |   | Deleted Rev B, number not reused |
| C205-01 | C205 Conference | Office | W2 | 2 | 84 | Conf | Conference phone | 13 | Under table, floor box by GC |
| C205-02 | C205 Conference | Office | W2 | 2 | 91 |   |   |   | Display, 60 in AFF |
| C206-01 | C206 QA / temperature lab | Office | W2 | 2 | 134 | Desk | Phone | 7 |   |
| C206-02 | C206 QA / temperature lab | Office | W2 | 2 | 139 | Desk | Phone | 7 |   |
| C206-03 | C206 QA / temperature lab | Office | W2 | 2 | 147 |   |   |   | Instrument bench, no phone |
| C207-01 | C207 Copy / mail | Office | W1 | 1 | 57 |   |   |   | Label printer |
| C207-02 | C207 Copy / mail | Office | W1 | 1 | 61 |   |   |   | Copier |
| C207-03 | C207 Copy / mail | Office | W2 | 2 | 65 |   |   |   | Bill-of-lading printer, no phone |
| C208-01 | C208 Corridor | Office | WP | 1 | 44 | Wall | Phone | 7 |   |
| AC-01 | Driver entrance | Office | AC | 1 | 121 |   | Door controller | 13 |   |
| AC-02 | C208 Corridor | Office | AC | 1 | 52 |   | Door controller | 13 | Dock side door |
| AC-03 | C209 IDF-C2 | Office | AC | 1 | 18 |   | Door controller | 13 |   |
| AP-01 | C201 Dispatch | Office | AP | 1 | 72 |   | Indoor AP | 25 | Ceiling grid |
| AP-02 | C204 Break / training | Office | AP | 1 | 129 |   | Indoor AP | 25 | Ceiling grid |
| DK-01 | Dock, doors 21/22 | Dock | D2 | 2 | 96 | Desk | Phone | 7 | Column mount, 48 in AFF |
| DK-02 | Dock, doors 23/24 | Dock | D2 | 2 | 124 | Desk | Phone | 7 | Column mount, 48 in AFF |
| DK-03 | Dock, doors 25/26 | Dock | D2 | 2 | 151 | Desk | Phone | 7 | Column mount, 48 in AFF |
| DK-04 | Dock, doors 27/28 | Dock | D2 | 2 | 178 | Desk | Phone | 7 | Column mount, 48 in AFF |
| DK-05 | Dock, doors 29/30 | Dock | D2 | 2 | 206 | Desk | Phone | 7 | Column mount, 48 in AFF |
| DK-06 | Dock, doors 31/32 | Dock | D2 | 2 | 233 | Desk | Phone | 7 | Column mount, 48 in AFF |
| DK-07 | Dock, north wall | Dock | WP | 1 | 110 | Wall | Phone | 7 |   |
| DK-08 | Dock, south wall | Dock | WP | 1 | 219 | Wall | Phone | 7 |   |
| AP-03 | Dock, bay 1 | Dock | AP | 1 | 104 |   | Industrial AP | 30 | Bar joist, 18 ft |
| AP-04 | Dock, bay 2 | Dock | AP | 1 | 148 |   | Industrial AP | 30 | Bar joist, 18 ft |
| AP-05 | Dock, bay 3 | Dock | AP | 1 | 192 |   | Industrial AP | 30 | Bar joist, 18 ft |
| AP-06 | Dock, bay 4 | Dock | AP | 1 | 236 |   | Industrial AP | 30 | Bar joist, 18 ft |
| CM-01 | Dock ceiling | Dock | CM | 1 | 92 |   | Camera | 13 |   |
| CM-02 | Dock ceiling | Dock | CM | 1 | 115 |   | Camera | 13 |   |
| CM-03 | Dock ceiling | Dock | CM | 1 | 138 |   | Camera | 13 |   |
| CM-04 | Dock ceiling | Dock | CM | 1 | 161 |   | Camera | 13 |   |
| CM-05 | Dock ceiling | Dock | CM | 1 | 184 |   | Camera | 13 |   |
| CM-06 | Dock ceiling | Dock | CM | 1 | 207 |   | Camera | 13 |   |
| CM-07 | Dock ceiling | Dock | CM | 1 | 230 |   | Camera | 13 |   |
| CM-08 | Dock ceiling | Dock | CM | 1 | 248 |   | Camera | 13 |   |
| AP-07 | Freezer, aisle 1 | Freezer | AP | 1 | 168 |   | Industrial AP | 30 | Beam mount, aim down aisle |
| AP-08 | Freezer, aisle 2 | Freezer | AP | 1 | 196 |   | Industrial AP | 30 | Beam mount, aim down aisle |
| AP-09 | Freezer, aisle 3 | Freezer | AP | 1 | 221 |   | Industrial AP | 30 | Beam mount, aim down aisle |
| AP-10 | Freezer, aisle 4 | Freezer | AP | 1 | 214 |   | Industrial AP | 30 | Beam mount, aim down aisle |
| AP-11 | Freezer, aisle 5 | Freezer | AP | 1 | 239 |   | Industrial AP | 30 | Beam mount, aim down aisle |
| AP-12 | Freezer, aisle 6 | Freezer | AP | 1 | 258 |   | Industrial AP | 30 | Beam mount, aim down aisle |

… (2 more rows in the original file)

**Sheet: Type codes**

| Type | Outlet | Cables | Far-end termination |
|---|---|---|---|
| W2 | Wall or counter outlet, 2-port faceplate (data and voice) | 2 | Two jacks |
| W1 | Wall outlet, 1-port faceplate | 1 | One jack |
| WP | Wall-phone outlet, wall-phone plate with studs | 1 | One jack |
| D2 | Dock station, 2-port gasketed surface box on column | 2 | Two jacks |
| AP | Wireless access point | 1 | Field-termination plug, direct to device |
| CM | Camera | 1 | Field-termination plug, direct to device |
| AC | Door controller | 1 | Field-termination plug, direct to device |
| Phone: Desk = desk phone, Wall = same phone on a wall-mount kit, Conf = conference phone, blank = none. |   |   |   |
| PoE (W) is the figure to use for switch loading. |   |   |   |

## Price\_Schedule\_Beech\_Grove\_PA-2025-022.pdf

[Open the file](inputs/Price_Schedule_Beech_Grove_PA-2025-022.pdf) · PDF, 45 KB

```
--- page 1 of 2 ---
Beech Grove Wire & Connectivity, LLC  |  Price schedule, PA-2025-022  |  Q4 2026
Page 1
Beech Grove Wire & Connectivity, LLC
1725 Main Street, Beech Grove, IN 46107
Agreement price schedule
Agreement PA-2025-022
Customer: Pogue Run Cold Storage, Inc., account 20871
Effective October 1 through December 31, 2026
Order desk: orders@beechgrovewireconn.com
Prices in US dollars, sales tax not included
Copper cable
Item no.
Description
UOM
Price
Lead, days
CW-6R-BL
Cat 6 U/UTP, riser (CMR), blue, 1,000 ft
BX
214.00
2
CW-6P-BL
Cat 6 U/UTP, plenum (CMP), blue, 1,000 ft (1 to 5 boxes)
BX
338.00
3
CW-6P-BL
Cat 6 U/UTP, plenum (CMP), blue, 1,000 ft (6 boxes and up)
BX
319.00
3
CW-6P-WH
Cat 6 U/UTP, plenum (CMP), white, 1,000 ft
BX
338.00
3
CW-6AR-BL
Cat 6A U/UTP, riser (CMR), blue, 1,000 ft
RL
348.00
3
CW-6AP-YL
Cat 6A U/UTP, plenum (CMP), yellow, 1,000 ft
RL
486.00
5
CW-6AX-BK
Cat 6A U/UTP, low-temperature jacket, rated -40 °C, oil and moisture
resistant, black, 1,000 ft
RL
572.00
10
CW-6X-BK
Cat 6 U/UTP, outdoor gel-filled, -20 °C, black, 1,000 ft
RL
296.00
5
Jacks, plates and plugs
Item no.
Description
UOM
Price
Lead, days
CW-J6-BL
Jack, Cat 6, keystone, blue, bag of 25
BG
112.50
2
CW-J6-WH
Jack, Cat 6, keystone, white, bag of 25
BG
112.50
2
CW-J6A-YL
Jack, Cat 6A, keystone, yellow, bag of 25
BG
221.25
3
CW-FP1-WH
Faceplate, single gang, 1-port keystone, white
EA
1.65
2
CW-FP2-WH
Faceplate, single gang, 2-port keystone, white
EA
1.70
2
CW-FP4-WH
Faceplate, single gang, 4-port keystone, white
EA
1.85
2
CW-WPP-SS
Wall-phone plate, stainless, studs, 1-port keystone
EA
6.40
3
CW-SB2-WH
Surface box, 2-port keystone, white, indoor
EA
4.10
2
CW-SB2-IP
Surface box, 2-port keystone, gasketed cover, IP66
EA
27.80
5
CW-FTP-6A
Field-termination plug, RJ45, Cat 6 / Cat 6A, 22-24 AWG, -40 °C, pack of 10
PK
118.00
5
CW-RJ-6
Crimp plug, RJ45, Cat 6, jar of 100
JR
46.00
2
Patch panels and cords
Item no.
Description
UOM
Price
Lead, days
CW-PP24-6
Patch panel, 24-port, Cat 6, loaded, 1U
EA
129.00
3
CW-PP48-6
Patch panel, 48-port, Cat 6, loaded, 2U
EA
236.00
3
CW-PP24-6A
Patch panel, 24-port, Cat 6A, loaded, 1U
EA
214.00
5
CW-PP48-6A
Patch panel, 48-port, Cat 6A, loaded, 2U
EA
402.00
5
CW-PC6-03BL
Patch cord, Cat 6, 3 ft, blue
EA
3.15
2
CW-PC6-05BL
Patch cord, Cat 6, 5 ft, blue
EA
3.60
2
CW-PC6-10BL
Patch cord, Cat 6, 10 ft, blue
EA
5.25
2
CW-PC6-05GN
Patch cord, Cat 6, 5 ft, green
EA
3.60
2
CW-PC6-10GN
Patch cord, Cat 6, 10 ft, green
EA
5.25
2
CW-PC6A-05YL
Patch cord, Cat 6A, 5 ft, yellow
EA
7.90
3
CW-PC6A-10YL
Patch cord, Cat 6A, 10 ft, yellow
EA
10.60
3

--- page 2 of 2 ---
Beech Grove Wire & Connectivity, LLC  |  Price schedule, PA-2025-022  |  Q4 2026
Page 2
Fiber cords (duplex, UPC)
Item no.
Description
UOM
Price
Lead, days
CW-FS-LCLC-2
OS2 single-mode, LC to LC, 2 m, yellow
EA
17.40
3
CW-FS-LCLC-3
OS2 single-mode, LC to LC, 3 m, yellow
EA
18.60
3
CW-FS-LCSC-3
OS2 single-mode, LC to SC, 3 m, yellow
EA
19.80
3
CW-FS-LCSC-5
OS2 single-mode, LC to SC, 5 m, yellow
EA
22.10
3
CW-FM4-LCLC-3
OM4 multimode, LC to LC, 3 m, aqua
EA
24.50
3
CW-FM4-LCSC-3
OM4 multimode, LC to SC, 3 m, aqua
EA
25.75
3
Racks, management and bonding
Item no.
Description
UOM
Price
Lead, days
CW-R2-45
Rack, 2-post, 45U, 19 in, black
EA
228.00
4
CW-R4-45
Rack, 4-post open frame, 45U, 19 in, depth adjustable 24-36 in, black
EA
612.00
5
CW-WC-12
Wall cabinet, 12U, hinged, 24 in deep
EA
418.00
5
CW-HM-1U
Horizontal cable manager, 1U, front, with cover
EA
31.50
3
CW-HM-2U
Horizontal cable manager, 2U, front, with cover
EA
44.00
3
CW-VM-45
Vertical cable manager, 45U, 6 in wide, with door
EA
186.00
4
CW-BK-R
Rack bonding kit: vertical bar, 6 AWG jumper, lugs, hardware
EA
78.00
3
Supports and consumables
Item no.
Description
UOM
Price
Lead, days
CW-JH-2
J-hook, 2 in, box of 25
BX
71.50
3
CW-JH-4
J-hook, 4 in, box of 25
BX
118.75
3
CW-HL-75
Hook-and-loop tie, 3/4 in, 75 ft roll, black
RL
24.80
2
CW-LB-100
Cable labels, self-laminating, printer cartridge of 100
CT
38.60
2
CW-LB-FP
Faceplate label strip, printer cartridge, 25 ft
CT
22.40
2
Terms
1. Lead is in working days from receipt of purchase order to delivery in Indianapolis.
2. UOM: EA each, KT kit, PR pair, PK pack, BG bag, BX box, RL reel or roll, CT cartridge, JR jar, TB tub, QT quart. Packs, bags and
boxes are not split.
3. Freight: $145.00 per order when the order includes cable reels or boxes, racks or cabinets (one truck delivery, split shipments at
no extra charge). All other orders, $45.00.
4. Net 30 days. Unopened boxes may be returned within 60 days.
```

## Price\_Schedule\_Kessler\_PA-2026-004.pdf

[Open the file](inputs/Price_Schedule_Kessler_PA-2026-004.pdf) · PDF, 42 KB

```
Kessler Test & Tool Co.  |  Price schedule, PA-2026-004  |  Q4 2026
Page 1
Kessler Test & Tool Co.
3305 Goshen Avenue, Fort Wayne, IN 46808
Agreement price schedule
Agreement PA-2026-004
Customer: Pogue Run Cold Storage, Inc., account K-1196
Effective October 1 through December 31, 2026
Order desk: orders@kesslertesttool.com
Prices in US dollars, sales tax not included
Copper test
Item no.
Description
UOM
Price
Lead, days
TR-PLA-6A
Permanent link adapter set, Cat 6A, for TR-8000 certifier (pair)
PR
1,690.00
4
TR-CHA-6A
Channel adapter set, Cat 6A, for TR-8000 certifier (pair)
PR
1,240.00
4
TR-PCA-6A
Patch cord test adapter, Cat 6A, for TR-8000 certifier; far-end adapter for
MPTL tests
EA
655.00
4
TR-8000
Cable certifier, copper, Cat 6A, main and remote units, channel adapters
KT
11,450.00
10
TR-VQ2
Wiremap and link-speed tester, PoE load test
EA
986.00
3
TR-TP20
Tone generator and probe set
KT
148.00
2
TR-TPF
Tone generator and probe set, noise-filtering
KT
236.00
2
Fiber test and cleaning
Item no.
Description
UOM
Price
Lead, days
TR-PM-SM
Optical power meter and 1310/1550 nm source set
KT
1,385.00
5
TR-VFL-1
Visual fault locator, 650 nm, 1 mW, 2.5 mm with 1.25 mm adapter
EA
94.00
2
TR-SC400
Fiber inspection scope, handheld video
EA
1,620.00
5
TR-CL-LC
One-click connector cleaner, 1.25 mm (LC), 750 cleans
EA
62.00
2
TR-CL-SC
One-click connector cleaner, 2.5 mm (SC/ST/FC), 750 cleans
EA
66.00
2
TR-WP-90
Lint-free fiber wipes, tub of 90
TB
14.50
2
Hand tools
Item no.
Description
UOM
Price
Lead, days
KT-PD-110
Punch-down tool, impact, 110 blade included
EA
58.00
2
KT-PDB-110
Replacement blade, 110, cut/seat
EA
23.50
2
KT-PDB-66
Replacement blade, 66, cut/seat
EA
23.50
2
KT-STR-6A
Jacket stripper, round cable, Cat 5e to 6A, adjustable depth
EA
38.00
2
KT-STR-FO
Fiber stripper, three-hole
EA
44.00
2
KT-FPT
Parallel-jaw press tool for field-termination plugs
EA
72.00
3
KT-CR-RJ
Crimp tool, RJ45/RJ11, ratchet
EA
49.00
2
KT-SNP
Electrician's scissors with notch
EA
19.75
2
Pulling and access
Item no.
Description
UOM
Price
Lead, days
KT-RS-2
Reel stand, steel, 2 reels to 24 in, 350 lb
EA
165.00
4
KT-GR-18
Glow rod set, 18 ft, fiberglass
KT
69.00
2
KT-FT-100
Fish tape, fiberglass, 100 ft
EA
82.00
2
KT-LUB-Q
Cable pulling lubricant, quart
QT
13.25
2
Terms
1. Lead is in working days from receipt of purchase order to delivery in Indianapolis.
2. UOM: EA each, KT kit, PR pair, PK pack, BG bag, BX box, RL reel or roll, CT cartridge, JR jar, TB tub, QT quart. Packs, bags and
boxes are not split.
3. Freight: included on orders of $2,500 or more before tax. Orders under $2,500, $38.50.
4. Net 30 days. Test adapters carry a 12-month warranty.
```

## Price\_Schedule\_Whitcomb\_PA-2025-018.pdf

[Open the file](inputs/Price_Schedule_Whitcomb_PA-2025-018.pdf) · PDF, 45 KB

```
--- page 1 of 2 ---
Whitcomb Network Supply, Inc.  |  Price schedule, PA-2025-018  |  Q4 2026
Page 1
Whitcomb Network Supply, Inc.
11480 Gradle Commerce Drive, Suite 140, Carmel, IN 46032
Agreement price schedule
Agreement PA-2025-018
Customer: Pogue Run Cold Storage, Inc., account PRC-4410
Effective October 1 through December 31, 2026
Account manager: Silvia Brown,
sbrown@whitcombnetworksupply.com
Prices in US dollars, sales tax not included
Access switches – Norvane AX series
Item no.
Description
UOM
Price
Lead, days
AX3224-P370
Switch, 24-port 1G PoE+, 370 W PoE budget, 4x 1G SFP uplink, not
stackable
EA
1,840.00
10
AX4224-P370
Switch, 24-port 1G PoE+, 370 W PoE budget, 4x 10G SFP+ uplink, stackable
EA
3,165.00
10
AX4248-T
Switch, 48-port 1G, no PoE, 4x 10G SFP+ uplink, stackable
EA
3,420.00
10
AX4248-P370
Switch, 48-port 1G PoE+, 370 W PoE budget, 4x 10G SFP+ uplink, stackable
EA
4,385.00
10
AX4248-P740
Switch, 48-port 1G PoE+, 740 W PoE budget, 4x 10G SFP+ uplink, stackable
EA
5,140.00
10
AX4248-U1440
Switch, 48-port 2.5G PoE++, 1,440 W PoE budget, 4x 10G SFP+ uplink,
stackable
EA
8,275.00
15
AX42-STK
Stacking kit for AX4200 series: one module and one 0.5 m stack cable. One
per switch
EA
765.00
10
AX42-SUP-1Y
Support, AX4200 series, next business day, 1 year
EA
268.00
2
AX42-SUP-3Y
Support, AX4200 series, next business day, 3 years
EA
690.00
2
Optics – Norvane
Item no.
Description
UOM
Price
Lead, days
NV-SFP-1G-SX
1G SFP, multimode 850 nm, LC duplex, 550 m
EA
88.00
3
NV-SFP-1G-LX
1G SFP, single-mode 1310 nm, LC duplex, 10 km
EA
126.00
3
NV-SFP-10G-SR
10G SFP+, multimode 850 nm, LC duplex, 400 m on OM4
EA
214.00
3
NV-SFP-10G-LR
10G SFP+, single-mode 1310 nm, LC duplex, 10 km
EA
398.00
5
NV-SFP-10G-ER
10G SFP+, single-mode 1550 nm, LC duplex, 40 km
EA
1,480.00
10
NV-DAC-10G-3M
10G SFP+ direct attach copper cable, 3 m
EA
72.00
3
Wireless – Norvane AS series
Item no.
Description
UOM
Price
Lead, days
AS-610
Access point, indoor, Wi-Fi 6, internal antennas, 0 to 50 °C, ceiling-grid mount
included
EA
585.00
5
AS-615
Access point, indoor, Wi-Fi 6E, internal antennas, 0 to 50 °C, ceiling-grid
mount included
EA
742.00
5
AS-680X
Access point, industrial, Wi-Fi 6E, IP67, -40 to 65 °C, four N-type antenna
ports. Antennas and mount not included
EA
1,395.00
10
AS-ANT-O4
Antenna, omnidirectional, 4 dBi, single N-type element, -40 °C
EA
46.50
5
AS-ANT-D8
Antenna, directional patch, 8 dBi, four-element with 4 N-type leads, -40 °C
EA
318.00
10
AS-ANT-D13
Antenna, directional sector, 13 dBi, two-element with 2 N-type leads, -40 °C
EA
404.00
10
AS-MNT-BC
Mount, beam clamp and articulating arm, for AS-680X
EA
64.00
5
AS-MNT-WL
Mount, wall, for AS-610 / AS-615
EA
21.00
5
AS-LIC-E-1Y
Management license, Essentials, per access point, 1 year
EA
84.00
1
AS-LIC-E-3Y
Management license, Essentials, per access point, 3 years
EA
216.00
1
AS-LIC-A-3Y
Management license, Advanced, per access point, 3 years
EA
351.00
1

--- page 2 of 2 ---
Whitcomb Network Supply, Inc.  |  Price schedule, PA-2025-018  |  Q4 2026
Page 2
Voice – Corliss IP telephony
Item no.
Description
UOM
Price
Lead, days
CT-420
IP phone, 4-line, 1G pass-through, PoE, 7 ft cord included (1 to 9)
EA
179.00
5
CT-420
IP phone, 4-line, 1G pass-through, PoE, 7 ft cord included (10 and up)
EA
164.00
5
CT-440
IP phone, 8-line color, 1G pass-through, PoE, 7 ft cord included
EA
248.00
5
CT-420-WMK
Wall-mount kit for CT-420
EA
22.50
5
CT-700
Conference phone, IP, PoE, 360° pickup, 25 ft cord included
EA
612.00
5
CT-LIC-STD
Voice endpoint license, Standard, perpetual, per phone
EA
92.00
1
CT-LIC-PRO
Voice endpoint license, Professional, perpetual, per phone
EA
148.00
1
Power – Halvorsen
Item no.
Description
UOM
Price
Lead, days
HV-1500R
UPS, 1500 VA / 1350 W, 120 V, 2U, plug 5-15P, 7 min at 1,000 W
EA
985.00
5
HV-2200R
UPS, 2200 VA / 1980 W, 120 V, 2U, plug 5-20P, outlets 5-20R, 17 min at
1,000 W, rail kit included
EA
1,760.00
8
HV-3000R
UPS, 3000 VA / 2700 W, 120 V, 2U, plug L5-30P, 25 min at 1,000 W, rail kit
included
EA
2,240.00
8
HV-3000RH
UPS, 3000 VA / 2700 W, 208 V, 2U, plug L6-20P, 25 min at 1,000 W, rail kit
included
EA
2,310.00
8
HV-NMC
UPS network management card, HV series
EA
329.00
5
HV-PDU-15
Rack PDU, 1U, 120 V 15 A, 8 outlets, plug 5-15P
EA
84.00
5
HV-PDU-20
Rack PDU, 1U, 120 V 20 A, 10 outlets 5-20R, plug 5-20P
EA
118.00
5
HV-PDU-30
Rack PDU, 1U, 120 V 30 A, 10 outlets, plug L5-30P
EA
176.00
5
Terms
1. Lead is in working days from receipt of purchase order to delivery in Indianapolis.
2. Freight: included on orders of $5,000 or more before tax. Orders under $5,000, $85.00.
3. Licenses and support are delivered by email to the account administrator.
4. Net 30 days.
```

## Purchasing\_Policy\_FN-07.pdf

[Open the file](inputs/Purchasing_Policy_FN-07.pdf) · PDF, 43 KB

```
--- page 1 of 2 ---
Pogue Run Cold Storage, Inc.  |  Purchasing Policy FN-07, section extract
Page 1
Pogue Run Cold Storage, Inc.
Purchasing Policy FN-07: Purchase Requisitions
Effective January 1, 2026. Owner: Nancy Weaver, Purchasing Manager.
1. Requisitions
1.1 Every purchase starts with Form PR-3. Use one PR-3 per supplier, with all items for that supplier on it. Do not
divide a purchase to stay under an approval limit.
1.2 Purchasing assigns the requisition number. Leave it blank.
1.3 Use the supplier's item number, description, unit of measure and current price. Enter whole selling units.
1.4 State the purpose in a few sentences that an approver outside the department can follow: what is being
bought, what it is for, and what depends on it.
1.5 Requisitions that include installed material carry a quantity worksheet, Form PR-3A, covering all of the
requisitions for the job. Include items filled wholly from stock so the storeroom can reserve them.
2. Suppliers and prices
2.1 Items covered by a purchase agreement are bought under that agreement. No further quotes are needed.
Purchases of $5,000 or more outside an agreement need three quotes.
2.2 Where more than one item on a price schedule meets the requirement, requisition the lowest-priced one.
3. Stock
3.1 Use stock before buying. Available stock is the quantity on hand, less reservations, less the minimum, and
never less than zero.
3.2 Do not add quantities to rebuild a minimum. The storeroom does that on its monthly stock order.
4. Approval limits
The limit applies to the requisition total, including freight and tax. All approvers up to the level shown sign. Enter
names and titles on the form and leave signature and date blank.
Requisition total
Approvers
Up to $5,000.00
Department director
$5,000.01 to $25,000.00
Department director; Joan Murray, Controller
Over $25,000.00
Department director; Joan Murray, Controller; Malia Mensah, Chief Operating
Officer
5. Account coding
Each line carries one account. Lines bought for a capital project also carry the project number, whatever the
account.
Account
Use for
1460 Prepaid software and support
Software licenses, subscriptions and support contracts of any term
1520 Construction in progress
Equipment and installed material for a capital project, including cords,
labels, ties and fixings
1535 Tools and test equipment, capital
Tools and test equipment with a unit price of $2,500 or more
6410 Telecom supplies
Materials for stock, repairs and moves, not for a capital project
6480 Small tools and test equipment
Tools and test equipment with a unit price under $2,500. These stay with
the department after a job, so they are not charged to the project and carry
no project number

--- page 2 of 2 ---
Pogue Run Cold Storage, Inc.  |  Purchasing Policy FN-07, section extract
Page 2
6. Tax and freight
6.1 Enter sales tax at 7% on goods and on freight charged by the supplier. Licenses, subscriptions and support
contracts are entered as non-taxable.
6.2 Enter freight from the supplier's schedule.
7. Dates
7.1 Enter the date each line must be in the storeroom. A line used in more than one phase of a job takes the
earliest date.
7.2 Purchasing issues the purchase order by the third working day after it receives a complete requisition.
Supplier lead time runs from that day. Check that the required date can be met, and say so on the form if it
cannot.
7.3 November 26 and 27, 2026 are company and supplier holidays and are not working days.
8. Delivery
Telecom goods are delivered to: Telecom Storeroom, Building A, Dock 2, 2240 Shelby Yard Road, Indianapolis,
IN 46203. Attention: Darnell Ferguson. The storeroom checks each delivery against the purchase order and
sends the packing slip to Purchasing the same day.
```

## Storeroom\_Count\_2026-11-06.xlsx

[Open the file](inputs/Storeroom_Count_2026-11-06.xlsx) · Excel workbook, 10 KB

**Sheet: Materials**

| Telecom Storeroom Count – Building A |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Count date: Friday, November 6, 2026   \|   Counted by: D. Ferguson |   |   |   |   |   |   |   |   |
| Bin | Item no. | Description | UOM | On hand | Reserved | Reserved for | Min | Notes |
| A1-01 | CW-6P-BL | Cat 6 plenum blue, 1,000 ft | BX | 4 | 1 | Bldg A moves, Dec | 1 | Full boxes only. Part box (abt 300 ft) on top shelf, patching use |
| A1-02 | CW-6R-BL | Cat 6 riser blue, 1,000 ft | BX | 2 | 0 |   | 1 |   |
| A1-03 | CW-6AP-YL | Cat 6A plenum yellow, 1,000 ft | RL | 1 | 0 |   | 0 | Full reel, bought for Bldg B, not used |
| A1-04 |   | Cat 5e plenum gray, 1,000 ft | BX | 3 | 0 |   | 0 | Old stock, do not use on new work |
| A1-05 | CW-6X-BK | Cat 6 outdoor black, 1,000 ft | RL | 1 | 1 | Guard shack | 0 |   |
| A2-01 | CW-J6-BL | Jack Cat 6 blue | EA | 24 | 0 |   | 10 | Counted as singles |
| A2-02 | CW-J6-WH | Jack Cat 6 white | EA | 41 | 0 |   | 10 | Analog lines, Bldg A |
| A2-03 |   | Jack Cat 5e ivory | EA | 87 | 0 |   | 0 | Old stock |
| A2-04 | CW-FP1-WH | Faceplate 1-port white | EA | 5 | 0 |   | 5 |   |
| A2-05 | CW-FP2-WH | Faceplate 2-port white | EA | 26 | 0 |   | 10 |   |
| A2-06 | CW-FP4-WH | Faceplate 4-port white | EA | 12 | 0 |   | 5 |   |
| A2-07 | CW-SB2-WH | Surface box 2-port, indoor | EA | 9 | 2 | Bldg A moves, Dec | 4 |   |
| A2-08 | CW-FTP-6A | Field-termination plug Cat 6/6A | EA | 7 | 0 |   | 4 | Counted as singles |
| A2-09 | CW-RJ-6 | Crimp plug Cat 6, jar of 100 | JR | 2 | 0 |   | 1 | One open |
| A3-01 | CW-PP48-6 | Patch panel 48-port Cat 6 | EA | 1 | 0 |   | 1 | Spare for MDF |
| A3-02 | CW-PP24-6 | Patch panel 24-port Cat 6 | EA | 2 | 0 |   | 1 |   |
| A3-03 | CW-HM-1U | Horizontal manager 1U | EA | 2 | 0 |   | 0 |   |
| A3-04 | CW-BK-R | Rack bonding kit | EA | 0 | 0 |   | 0 |   |
| B1-01 | CW-PC6-03BL | Patch cord Cat 6 3 ft blue | EA | 52 | 0 |   | 20 |   |
| B1-02 | CW-PC6-05BL | Patch cord Cat 6 5 ft blue | EA | 34 | 0 |   | 20 |   |
| B1-03 | CW-PC6-10BL | Patch cord Cat 6 10 ft blue | EA | 41 | 12 | Bldg A moves, Dec | 15 |   |
| B1-04 | CW-PC6-05GN | Patch cord Cat 6 5 ft green | EA | 6 | 0 |   | 5 |   |
| B1-05 | CW-PC6A-05YL | Patch cord Cat 6A 5 ft yellow | EA | 3 | 0 |   | 4 | Below min, on Dec stock order |
| B1-06 |   | Patch cord Cat 5e assorted | EA | 60 | 0 |   | 0 | Old stock, mixed lengths |
| B2-01 | CW-FS-LCLC-2 | Fiber cord OS2 LC-LC 2 m | EA | 4 | 0 |   | 2 |   |
| B2-02 | CW-FS-LCSC-5 | Fiber cord OS2 LC-SC 5 m | EA | 1 | 0 |   | 1 |   |
| B2-03 | CW-FM4-LCLC-3 | Fiber cord OM4 LC-LC 3 m | EA | 6 | 0 |   | 2 | Bldg A core to servers |
| B2-04 |   | Fiber cord OM1 ST-SC 3 m | EA | 4 | 0 |   | 0 | Old stock |
| B3-01 | NV-SFP-10G-LR | 10G SFP+ LR | EA | 3 | 1 | Bldg B uplink | 1 |   |
| B3-02 | NV-SFP-10G-SR | 10G SFP+ SR | EA | 4 | 0 |   | 2 |   |
| B3-03 | NV-SFP-1G-LX | 1G SFP LX | EA | 5 | 0 |   | 1 | Pulled from Bldg B |
| B3-04 | NV-DAC-10G-3M | 10G DAC 3 m | EA | 2 | 0 |   | 1 |   |
| C1-01 | AS-615 | Access point, indoor | EA | 3 | 1 | Bldg A boardroom | 0 | Hardware only, no management license |
| C1-02 | CT-420 | IP phone 4-line | EA | 9 | 2 | New hires, Bldg A | 3 |   |
| C1-03 | CT-420-WMK | Wall-mount kit for CT-420 | EA | 1 | 0 |   | 0 |   |
| C1-04 | CT-LIC-STD | Voice endpoint license, Standard (unassigned) | EA | 8 | 2 | New hires, Bldg A | 2 | Per call server report 11/5 |
| C1-05 |   | Analog desk phone, beige | EA | 11 | 0 |   | 0 | Old stock |
| C2-01 | HV-PDU-15 | Rack PDU 15 A | EA | 1 | 0 |   | 0 |   |
| C2-02 | HV-1500R | UPS 1500 VA | EA | 1 | 1 | MDF spare | 0 | Batteries dated 2023 |
| D1-01 | CW-JH-2 | J-hook 2 in | EA | 12 | 0 |   | 0 | Open box |
| D1-02 | CW-HL-75 | Hook-and-loop 3/4 in roll | RL | 2 | 0 |   | 1 |   |
| D1-03 | CW-LB-100 | Cable label cartridge, 100 | CT | 1 | 0 |   | 2 | Below min, on Dec stock order |
| D1-04 | CW-LB-FP | Faceplate label cartridge | CT | 3 | 0 |   | 1 |   |

**Sheet: Tools and test gear**

| Tools and Test Gear Check |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Checked November 6, 2026, D. Ferguson. REPLACE items are wanted before the IDF-C2 job starts. |   |   |   |   |   |   |
| Tag | Tool | Item no. | Held | Condition | Qty to replace | Notes |
| T-01 | Cable certifier TR-8000, main and remote | TR-8000 | 1 | CAL DUE | 0 | Calibration booked under service PO 26-1187, back 11/20. Nothing to buy |
| T-02 | Permanent link adapter set, Cat 6A | TR-PLA-6A | 1 | REPLACE | 1 | Contacts worn, fails reference check |
| T-03 | Channel adapter set, Cat 6A | TR-CHA-6A | 1 | OK | 0 |   |
| T-04 | Wiremap / link-speed tester | TR-VQ2 | 2 | OK | 0 |   |
| T-05 | Tone and probe set | TR-TP20 | 2 | REPLACE | 1 | One probe dead. Standard type is fine |
| T-06 | Power meter and source, 1310/1550 | TR-PM-SM | 1 | OK | 0 | Cal good to 5/2027 |
| T-07 | Visual fault locator | TR-VFL-1 | 1 | REPLACE | 1 | Dropped, no output |
| T-08 | Fiber inspection scope | TR-SC400 | 1 | OK | 0 |   |
| T-09 | One-click cleaner, LC | TR-CL-LC | 2 | REPLACE | 2 | Both spent |
| T-10 | One-click cleaner, SC | TR-CL-SC | 1 | REPLACE | 1 | Spent |
| T-11 | Fiber wipes, tub | TR-WP-90 | 3 | OK | 0 |   |
| T-12 | Punch-down tool, impact | KT-PD-110 | 4 | OK | 0 | Bodies good, see T-13 |
| T-13 | 110 blades | KT-PDB-110 | 4 | REPLACE | 4 | All four dull or chipped |
| T-14 | 66 blades | KT-PDB-66 | 2 | OK | 0 |   |
| T-15 | Jacket stripper, round cable | KT-STR-6A | 4 | REPLACE | 2 | Two will not hold depth on 6A |
| T-16 | Press tool for field-termination plugs | KT-FPT | 2 | REPLACE | 1 | One missing since Bldg B job |
| T-17 | Crimp tool RJ45/RJ11 | KT-CR-RJ | 3 | OK | 0 |   |
| T-18 | Reel stand, 2-reel | KT-RS-2 | 2 | REPLACE | 1 | One bent, unsafe, tagged out |
| T-19 | Glow rod set | KT-GR-18 | 2 | OK | 0 |   |
| T-20 | Fish tape 100 ft | KT-FT-100 | 1 | OK | 0 |   |
| T-21 | Coax tester |   | 1 | RETIRE | 0 | No coax left on site. Do not replace |
| T-22 | Label printer, handheld |   | 2 | OK | 0 |   |
