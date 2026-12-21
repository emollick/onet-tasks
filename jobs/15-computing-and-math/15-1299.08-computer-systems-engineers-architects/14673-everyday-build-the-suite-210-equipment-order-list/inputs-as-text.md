# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BathyBench\_6\_system\_requirements.pdf

[Open the file](inputs/BathyBench_6_system_requirements.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Halden Marine Software   |   BathyBench 6.0 system requirements, rev. C, September 2026
Page 1
BathyBench 6.0
System requirements and license price sheet, North America. Rev. C, September 2026
1. Workstations
Pick the column by the largest project the workstation will open for cleaning and gridding. These are the minimums
we support, not averages.
Standard project
Large project
Soundings in one project
Up to 1 billion
Over 1 billion, to 5 billion
Processor
12 cores, x86-64 with AVX2
16 cores, x86-64 with AVX2
Memory
64 GB
128 GB (ECC recommended)
Graphics
12 GB VRAM
16 GB VRAM
Scratch drive
1 TB NVMe, may share with OS
2 TB NVMe, separate from OS drive
Network to project storage
1 GbE (local project copies)
10 GbE (projects opened in place)
Operating system
Windows 11 Pro, 64-bit
Windows 11 Pro, 64-bit
Display
1080p or better
4K recommended
Workstations used only to view and check finished surfaces need the Standard column, whatever the size of the
source project. Version 6 will not install with less than 12 GB of VRAM.
2. Project storage
Project folders may sit on any SMB 3 file share. For several users opening large projects in place, connect the
storage at 10 GbE or faster, with at least two 10 GbE links for four or more users. An array of eight or more 7,200 rpm
drives is enough for up to ten users, because working tiles are cached on the local scratch drive.
3. Licensing
Floating seats are counted by the license server at the moment of use. One seat is taken for each person with the
program open, for processing or for checking surfaces, and is given back when the program closes. License server
version 4 or later (shipped with BathyBench 5.2 and up) serves version 6 seats. New seats are added to your existing
license file by email, normally within two business days.

--- page 2 of 2 ---
Halden Marine Software   |   BathyBench 6.0 system requirements, rev. C, September 2026
Page 2
4. License prices (USD, before tax)
Part no.
Item
Price
Notes
BB6-FLT
BathyBench 6 floating seat
$6,900
Perpetual. First year of support included
BB6-NL
BathyBench 6 node-locked seat
$5,200
Perpetual. One named computer, cannot be
shared
BB6-FLT-M
Support renewal, floating, 1 yr
$1,240
From year two
BB6-NL-M
Support renewal, node-locked, 1 yr
$935
From year two
BB6-UPG
Upgrade from version 5, per seat
$1,850
Not needed if support is current
BB6-TRN
Online training, 2 days
$1,600
Up to six people
Prices are good through December 31, 2026. Order direct from Halden at orders@haldenmarine.com with your
customer number. Halden products are not sold through resellers.
5. Checked with
Component
Checked
Workstations
Larkfield T5 (with 128 GB), Larkfield T6-16128 and T6-32256, other makes that meet section 1
File storage
Stowell R0812, R1212, R1612; Windows Server 2022 and 2025
10 GbE cards
Larkfield NIC-10T1 and NIC-10S2
Not supported
Virtual desktops, remote desktop sessions with software graphics, Windows 10
```

## HarborIsland\_price\_sheet\_Q-26-11847.xlsx

[Open the file](inputs/HarborIsland_price_sheet_Q-26-11847.xlsx) · Excel workbook, 11 KB

**Sheet: Price sheet**

| Harbor Island Technology Supply |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Customer price sheet Q-26-11847   \|   Meadow Point Hydrographic, Seattle   \|   Prepared 11/5/2026 by Rachel Espinoza   \|   Prices hold through 12/4/2026 |   |   |   |   |   |   |
| Prices before tax. Free ground delivery to Seattle over \$1,000. Lead time is from receipt of order. |   |   |   |   |   |   |
| Make | Part no. | Item | Details | List | Your price | Lead time |
| Workstations and parts |   |   |   |   |   |   |
| Larkfield | T6-1264 | T6 tower workstation, standard | 12-core, 64 GB DDR5 ECC, 12 GB GPU, 1 TB NVMe, 2.5GbE RJ45, Win 11 Pro, keyboard/mouse, 3-yr on-site | 3895 | 3420 | 1 week |
| Larkfield | T6-16128 | T6 tower workstation, performance | 16-core, 128 GB DDR5 ECC, 16 GB GPU, 1 TB NVMe OS + 2 TB NVMe scratch, 2.5GbE RJ45, PCIe x4 slot open, Win 11 Pro, keyboard/mouse, 3-yr on-site | 6250 | 5480 | 2 weeks |
| Larkfield | T6-32256 | T6 tower workstation, extreme | 32-core, 256 GB DDR5 ECC, 24 GB GPU, 1 TB NVMe OS + 4 TB NVMe scratch, 2.5GbE RJ45, PCIe x4 slot open, Win 11 Pro, keyboard/mouse, 3-yr on-site | 11400 | 9960 | 4 weeks |
| Larkfield | G5-1264 | G5 compact workstation | 12-core, 64 GB DDR5, 12 GB GPU, 2 TB NVMe, 1GbE RJ45, Win 11 Pro, 3-yr on-site | 2980 | 2610 | In stock |
| Larkfield | N14-16 | N14 laptop, 14 in | 8-core, 16 GB, 512 GB, Wi-Fi 6E, Win 11 Pro, 3-yr depot | 1490 | 1285 | In stock |
| Larkfield | MK-T5-64E | Memory kit for T5 / T6 | 64 GB (2 x 32) DDR5 ECC UDIMM | 560 | 468 | In stock |
| Larkfield | MK-T3-64 | Memory kit for T3 | 64 GB (2 x 32) DDR4 UDIMM | 330 | 275 | In stock |
| Larkfield | NIC-10T1 | 10GbE network card, RJ45 | 1 x 10GBASE-T, PCIe 3.0 x4, fits T3 / T5 / T6 | 265 | 218 | In stock |
| Larkfield | NIC-10S2 | 10GbE network card, SFP+ | 2 x SFP+, PCIe 3.0 x8, fits T5 / T6 / R1 | 310 | 259 | In stock |
| Larkfield | SSD-2T-M2 | NVMe drive for T5 / T6 | 2 TB, M.2, PCIe 4.0 | 245 | 204 | In stock |
| Monitors and desk items |   |   |   |   |   |   |
| Brightmoor | U27 | 27 in monitor | 4K IPS, DP / HDMI / USB-C, DP cable in box | 499 | 429 | In stock |
| Brightmoor | U32 | 32 in monitor | 4K IPS, DP / HDMI / USB-C, DP cable in box | 749 | 655 | 1 week |
| Brightmoor | P24 | 24 in monitor | 1080p, DP / HDMI | 189 | 159 | In stock |
| Brightmoor | ARM-2 | Dual monitor arm | Two 27 in, desk clamp | 189 | 152 | In stock |
| Various | HS-USB | Headset, USB, Teams |   | 79 | 64 | In stock |
| Various | CAM-1080 | Webcam, 1080p USB |   | 85 | 69 | In stock |
| Drive docks and KVM |   |   |   |   |   |   |
| Portlock | DK1-10G | Drive dock, single bay | 2.5 / 3.5 in SATA, USB-C 10 Gb/s | 75 | 59 | In stock |
| Portlock | DK2-10G | Drive dock, dual bay | 2 x 2.5 / 3.5 in SATA, both readable at once, USB-C 10 Gb/s | 129 | 104 | In stock |
| Portlock | DK2-U2 | Drive dock, dual bay U.2 | 2 x U.2 / U.3 NVMe, USB-C 20 Gb/s | 419 | 365 | 3 weeks |
| Portlock | KV4-H | KVM switch, 4 port | HDMI + USB, no computer cables in box | 265 | 219 | In stock |
| Portlock | KV8-H | KVM switch, 8 port | HDMI + USB, rack or bench, no computer cables in box | 625 | 538 | 1 week |
| Portlock | KVC-H6 | KVM cable set, 6 ft | HDMI + USB, one per computer | 34 | 27 | In stock |
| Storage |   |   |   |   |   |   |
| Stowell | R0812 | Storage unit, 8 bay, 2U | 2 x SFP+, 1 x 1GbE management, 32 GB ECC, dual power, 27 in deep, 210 W max with drives. Drives to 24 TB. No drives | 3650 | 3190 | 1 week |
| Stowell | R1212 | Storage unit, 12 bay, 2U | 2 x SFP+, 1 x 1GbE management, 64 GB ECC, dual power, 27 in deep, 320 W max with drives. Drives to 24 TB. No drives | 5350 | 4690 | 2 weeks |
| Stowell | R1612 | Storage unit, 16 bay, 3U | 2 x SFP+, 1 x 1GbE management, 64 GB ECC, dual power, 28 in deep, 430 W max with drives. Drives to 24 TB. No drives | 7900 | 6950 | 5 weeks |
| Stowell | RK-2U | Rail kit, 2U, 4-post | R0812 / R1212, not in box | 125 | 99 | In stock |
| Stowell | RK-3U | Rail kit, 3U, 4-post | R1612, not in box | 155 | 124 | In stock |
| Stowell | HD-12T | Drive, 12 TB | Enterprise SATA 7,200 rpm, 5-yr | 365 | 312 | In stock |
| Stowell | HD-16T | Drive, 16 TB | Enterprise SATA 7,200 rpm, 5-yr | 449 | 389 | In stock |
| Stowell | HD-20T | Drive, 20 TB | Enterprise SATA 7,200 rpm, 5-yr | 549 | 478 | In stock |
| Stowell | HD-24T | Drive, 24 TB | Enterprise SATA 7,200 rpm, 5-yr | 659 | 574 | In stock |
| Network |   |   |   |   |   |   |
| Corvane | CX-4124P | Switch, 24 port PoE+ | 24 x 1GbE PoE+ (370 W PoE), 4 x SFP+, managed, 1U, 48 W max before PoE | 2690 | 2240 | In stock |
| Corvane | CX-4148P | Switch, 48 port PoE+ | 48 x 1GbE PoE+ (370 W PoE), 4 x SFP+, managed, 1U, 62 W max before PoE | 4150 | 3470 | 1 week |
| Corvane | CX-4148FP | Switch, 48 port PoE+, full power | 48 x 1GbE PoE+ (740 W PoE), 4 x SFP+, managed, 1U, 70 W max before PoE | 5190 | 4360 | 3 weeks |
| Corvane | CX-6012T | Switch, 10 Gb, 12 + 4 | 12 x 10GBASE-T, 4 x SFP+, managed, 1U, no PoE, 98 W max | 3790 | 3180 | 1 week |
| Corvane | CX-6016T | Switch, 10 Gb, 16 + 8 | 16 x 10GBASE-T, 8 x SFP+, managed, 1U, no PoE, 145 W max | 4980 | 4190 | 2 weeks |
| Corvane | CX-6024S | Switch, 10 Gb fiber, 24 port | 24 x SFP+, managed, 1U, no PoE, 110 W max | 5600 | 4720 | 2 weeks |
| Corvane | W62 | Wireless AP, Wi-Fi 6E | 1 x 2.5GbE (runs at 1 Gb), PoE+ (802.3at), 24 W max, ceiling mount in box | 795 | 668 | In stock |
| Corvane | W74 | Wireless AP, Wi-Fi 7 | 1 x 10GbE, PoE++ (802.3bt), 39 W max, ceiling mount in box | 1495 | 1270 | 6 weeks |
| Corvane | LIC-SW-3Y | Cloud management license, switch | Any CX switch, 3 yr | 720 | 612 | Email |
| Corvane | LIC-AP-3Y | Cloud management license, AP | Any W-series AP, 3 yr | 290 | 246 | Email |
| Corvane | SFP-10G-SR | Optic, 10 Gb multimode | 850 nm, LC duplex, to 400 m on OM4 | 120 | 94 | In stock |
| Corvane | SFP-10G-LR | Optic, 10 Gb single-mode | 1310 nm, LC duplex, to 10 km on OS2 | 240 | 198 | In stock |
| Corvane | DAC-10G-1M | DAC cable, SFP+ to SFP+, 1 m | Works with Corvane and Stowell | 55 | 43 | In stock |
| Corvane | DAC-10G-3M | DAC cable, SFP+ to SFP+, 3 m | Works with Corvane and Stowell | 69 | 54 | In stock |
| Patch cords |   |   |   |   |   |   |
| Various | C6A-03-BL | Cat 6A patch cord, 3 ft, blue |   | 9 | 6.8 | In stock |
| Various | C6A-10-BL | Cat 6A patch cord, 10 ft, blue |   | 15 | 11.4 | In stock |
| Various | C6-03-BL | Cat 6 patch cord, 3 ft, blue |   | 5 | 3.6 | In stock |
| Various | C6-10-GY | Cat 6 patch cord, 10 ft, gray |   | 8 | 6.1 | In stock |
| Various | FP-OM4-2M | Fiber patch cord, OM4, LC-LC duplex, 2 m |   | 24 | 17.5 | In stock |

… (17 more rows in the original file)

**Sheet: UPS runtimes**

| Powerhaven PH series - minutes on battery by load (new batteries) |   |   |   |
|---|---|---|---|
| Load (W) | PH1500 | PH2200 | PH3000 |
| 200 | 32 | 68 | 94 |
| 400 | 14 | 38 | 55 |
| 600 | 8 | 25 | 37 |
| 800 | 5 | 17 | 26 |
| 1000 | 3 | 12 | 19 |
| 1400 | - | 8 | 12 |
| 1900 | - | 5 | 8 |
| 2600 | - | - | 5 |

## Interbay\_4471\_Suite\_210\_cabling.pdf

[Open the file](inputs/Interbay_4471_Suite_210_cabling.pdf) · PDF, 8 KB

```
--- page 1 of 2 ---
INTERBAY STRUCTURED CABLING, Seattle
Job 4471   Meadow Point Hydrographic, Suite 210
JACK LOCATIONS
Drawn: R. Hart   11/6/2026   Rev 3
T-1
SHEET
PROCESSING
34 x 22 ft
CHARTING
18 x 22 ft
CLOSET 210T
13 x 10 ft
COPY / KITCHEN
13 x 12 ft
OPEN AREA
CORRIDOR
CONFERENCE
22 x 14 ft
EQUIPMENT SHOP
43 x 22 ft
CAGE
14 x 12 ft
SUITE ENTRY
Desk 1
P1-A, B
Desk 5
P5-A, B
Desk 2
P2-A, B
Desk 6
P6-A, B
Desk 3
P3-A, B
Desk 7
P7-A, B
Desk 4
P4-A, B
Desk 8
P8-A, B
Desk 1
G1-A, B
Desk 2
G2-A, B
Desk 3
G3-A, B
Plotter
G4
Rack
20 A, 5-20R
fiber to 200
Copier
X1
Table, seats 10
C3 (floor box)
C1
C2
display wall
18'-0" display to farthest seat
Bench
M1
M2
M3
M4
M5
M6
M7
M8
AP
W1
AP
W2
AP
W3
V1
V2
E1 (wall phone)
KEY
Triangle: data jack(s), RJ45
Circle: ceiling access point
Square: ceiling camera
NOTES
1. Suite is 65 x 50 ft, 3,250 sq ft.
    Open ceiling, drywall partitions.
2. 41 RJ45 jacks, see sheet T-2.
3. All home runs to the rack
    in 210T.
4. 4 in sleeve and conduit to the
    Suite 200 server closet
    through the demising wall.
SCALE (ft)
0
5
10

--- page 2 of 2 ---
INTERBAY STRUCTURED CABLING, Seattle
Job 4471   Meadow Point Hydrographic, Suite 210
JACK SCHEDULE AND SCOPE
Drawn: R. Hart   11/6/2026   Rev 3
T-2
SHEET
JACK SCHEDULE (all Cat 6A U/UTP, one RJ45 each)
Jack
Location
Use
Run, ft
P1-A
Processing desk 1
Data
80
P1-B
Processing desk 1
Data
80
P2-A
Processing desk 2
Data
73
P2-B
Processing desk 2
Data
73
P3-A
Processing desk 3
Data
66
P3-B
Processing desk 3
Data
66
P4-A
Processing desk 4
Data
59
P4-B
Processing desk 4
Data
59
P5-A
Processing desk 5
Data
70
P5-B
Processing desk 5
Data
70
P6-A
Processing desk 6
Data
63
P6-B
Processing desk 6
Data
63
P7-A
Processing desk 7
Data
56
P7-B
Processing desk 7
Data
56
P8-A
Processing desk 8
Data
49
P8-B
Processing desk 8
Data
49
G1-A
Charting desk 1
Data
52
G1-B
Charting desk 1
Data
52
G2-A
Charting desk 2
Data
46
G2-B
Charting desk 2
Data
46
G3-A
Charting desk 3
Data
40
Jack
Location
Use
Run, ft
G3-B
Charting desk 3
Data
40
G4
Charting, plotter
Data
41
M1
Shop bench, left end
Data, drive copy PC
92
M2
Shop bench, position 1
Data, PC setup
89
M3
Shop bench, position 2
Data, PC setup
86
M4
Shop bench, position 3
Data, PC setup
83
M5
Shop bench, position 4
Data, PC setup
80
M6
Shop bench, position 5
Data, PC setup
77
M7
Shop bench, position 6
Data, PC setup
74
M8
Shop bench, right end
Data, label printer
70
C1
Conference, display wall
Data, video bar
118
C2
Conference, display wall
Data, display
120
C3
Conference, floor box
Data, table panel
112
X1
Copy area
Data, copier
34
E1
Suite entry, wall at 54 in
Phone
39
W1
Processing ceiling
Access point
64
W2
Charting ceiling
Access point
36
W3
Shop ceiling
Access point
72
V1
Corridor, facing entry
Camera
37
V2
Cage ceiling
Camera
56
INTERBAY SUPPLIES AND INSTALLS
41 Cat 6A home runs, jacks, plates and labels. Certified to 10 Gb.
One 48-port Cat 6A patch panel, 1U, with cable manager, 1U.
12-strand OM4 multimode between 210T and the Suite 200 server closet, 210 ft. LC duplex
panels both ends, 1U in 210T. Twelve strands tested, all available.
One 24U four-post rack, 30 in deep, square hole, grounded, with two 1U shelves.
Hangs the access points, cameras, wall phone, conference display and video bar, with the
device-end cords for ceiling and wall devices. Plywood backing at the display wall is in.
BY OTHERS (ELECTRICAL, DONE 10/22)
One dedicated 120 V, 20 A circuit at the rack, NEMA 5-20R duplex. No other power in the
closet.
BY OWNER
Switches, optics, DACs, storage, UPS, access points, cameras, phone, display and mount,
video bar.
Patch cords at the rack and the desks. Fiber patch cords at both closets.
DATES
Rough-in done 11/6. Trim and test 11/30 to 12/4. Interbay back on site 12/15 to hang owner
equipment.
```

## MPH\_equipment\_and\_licenses.xlsx

[Open the file](inputs/MPH_equipment_and_licenses.xlsx) · Excel workbook, 12 KB

**Sheet: Equipment**

| Meadow Point Hydrographic - equipment list |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Last walk-through 10/16/2026 (E. Flores) |   |   |   |   |   |   |   |   |   |
| Tag | Type | Make / model | Specs | Assigned to | Suite | Bought | Qty | Status | Notes |
| Processing |   |   |   |   |   |   |   |   |   |
| MPH-0188 | Workstation | Larkfield T5 | 16-core, 64 GB DDR5 ECC (2 x 32, 2 of 4 slots open), 16 GB GPU, 1 TB OS + 2 TB NVMe scratch, 1GbE RJ45, PCIe x4 slot open, USB-C 10 Gb/s, Win 11 Pro | Processing seat 1 (Luz) | 200 | 2024-03-12 | 1 | In use |   |
| MPH-0189 | Workstation | Larkfield T5 | 16-core, 64 GB DDR5 ECC (2 x 32, 2 of 4 slots open), 16 GB GPU, 1 TB OS + 2 TB NVMe scratch, 1GbE RJ45, PCIe x4 slot open, USB-C 10 Gb/s, Win 11 Pro | Processing seat 2 | 200 | 2024-03-12 | 1 | In use |   |
| MPH-0190 | Workstation | Larkfield T5 | 16-core, 64 GB DDR5 ECC (2 x 32, 2 of 4 slots open), 16 GB GPU, 1 TB OS + 2 TB NVMe scratch, 1GbE RJ45, PCIe x4 slot open, USB-C 10 Gb/s, Win 11 Pro | Processing seat 3 | 200 | 2024-03-12 | 1 | In use |   |
| MPH-0121 | Workstation | Larkfield T3 | 8-core, 64 GB DDR4 (4 x 16), 8 GB GPU, 1 TB SSD, 1GbE RJ45, PCIe x4 slot open, USB-C 10 Gb/s, Win 11 Pro | Processing seat 4 | 200 | 2020-09-02 | 1 | In use | Fan replaced 2/25 |
| MPH-0122 | Workstation | Larkfield T3 | 8-core, 64 GB DDR4 (4 x 16), 8 GB GPU, 1 TB SSD, 1GbE RJ45, PCIe x4 slot open, USB-C 10 Gb/s, Win 11 Pro | Processing seat 5 | 200 | 2020-09-02 | 1 | In use |   |
| MPH-0191 | Monitor | Brightmoor U27 | 27 in, 4K | Processing seats 1-3, two each | 200 | 2024-03-12 | 6 | In use | tags 0191-0196 |
| MPH-0123 | Monitor | Brightmoor P24 | 24 in, 1080p, HDMI/DP | Processing seats 4-5, two each | 200 | 2020-09-02 | 4 | In use | tags 0123-0126 |
| Charting / GIS |   |   |   |   |   |   |   |   |   |
| MPH-0211 | Workstation | Larkfield G5 | 12-core, 64 GB DDR5, 12 GB GPU, 2 TB NVMe, 1GbE RJ45, Win 11 Pro | Charting seat 1 (Hannah) | 200 | 2025-05-20 | 1 | In use |   |
| MPH-0212 | Workstation | Larkfield G5 | 12-core, 64 GB DDR5, 12 GB GPU, 2 TB NVMe, 1GbE RJ45, Win 11 Pro | Charting seat 2 | 200 | 2025-05-20 | 1 | In use |   |
| MPH-0213 | Workstation | Larkfield G5 | 12-core, 64 GB DDR5, 12 GB GPU, 2 TB NVMe, 1GbE RJ45, Win 11 Pro | Charting seat 3 | 200 | 2025-05-20 | 1 | In use |   |
| MPH-0214 | Monitor | Brightmoor U27 | 27 in, 4K | Charting seats 1-3, two each | 200 | 2025-05-20 | 6 | In use | tags 0214-0219 |
| MPH-0098 | Plotter | 36 in roll-feed, 6-color | 1GbE | Charting | 200 | 2019-04-08 | 1 | In use | Moves with charting |
| MPH-0205 | Server | Larkfield R1 (GIS) | 8-core, 64 GB, 4 x 4 TB RAID 10 | Server closet | 200 | 2024-11-06 | 1 | In use | Stays |
| Equipment shop |   |   |   |   |   |   |   |   |   |
| MPH-0175 | Laptop | Larkfield N14 | i7, 16 GB, Wi-Fi 6 | Shop techs | 200 | 2023-06-01 | 2 | In use |   |
| MPH-0140 | Label printer | 4 in thermal | 100 Mb Ethernet | Shop | 200 | 2021-07-15 | 1 | In use | Moves with shop |
| MPH-0220 | Acquisition PC | Rackmount 2U, HDMI/USB, 2 x 1GbE | 8-core, 32 GB, removable 2.5 in SATA bays | Boat kits | Field | 2025-02-10 | 8 | In use | tags 0220-0227; HDMI out |
| MPH-0228 | Field data drive | 8 TB 2.5 in SATA SSD in caddy | About 500 MB/s | Boat kits | Field | 2025-02-10 | 14 | In use | tags 0228-0241 |
| Everybody else |   |   |   |   |   |   |   |   |   |
| MPH-0160 | Laptop | Larkfield N14 | i5, 16 GB | Admin, PMs, principals | 200 | 2023-06-01 | 11 | In use |   |
| MPH-0198 | Laptop | Larkfield N14 Rugged | i7, 32 GB | Field crew | 200/Field | 2024-08-19 | 13 | In use |   |
| MPH-0143 | Copier/printer | Color MFP, 35 ppm | 1GbE | General office | 200 | 2021-10-04 | 1 | In use | Stays in 200 |
| MPH-0181 | Copier/printer | Mono MFP, 45 ppm | 1GbE | (was field office, Anacortes) | Storage | 2023-09-14 | 1 | Stored | Works, goes to 210 copy area |
| MPH-0202 | Video bar | Confera R20 + touch panel | Teams Rooms | Conference, Suite 200 | 200 | 2024-09-03 | 1 | In use | Stays |
| MPH-0203 | Display | 65 in 4K |   | Conference, Suite 200 | 200 | 2024-09-03 | 1 | In use | Stays |
| Network, storage, security - server closet, Suite 200 |   |   |   |   |   |   |   |   |   |
| MPH-0183 | Switch (core) | Corvane CX-4124 | 24 x 1GbE, 4 x SFP+ (ports 25-26 used, 27-28 open) | Server closet | 200 | 2023-11-28 | 1 | In use | Name: sw-core |
| MPH-0184 | Switch | Corvane CX-4148P | 48 x 1GbE PoE+, 4 x SFP+ | Server closet | 200 | 2023-11-28 | 1 | In use | 43 of 48 ports used |
| MPH-0185 | Firewall | Corvane FX-200 | 1 Gb internet | Server closet | 200 | 2023-11-28 | 1 | In use | Serves both suites |
| MPH-0186 | Wireless AP | Corvane W62 | Wi-Fi 6E | Ceiling | 200 | 2023-11-28 | 4 | In use |   |
| MPH-0152 | Storage | Stowell R1208 | 12 x 8 TB, 80 TB usable, 71 TB used | Server closet | 200 | 2021-12-09 | 1 | In use | Becomes the archive box |
| MPH-0153 | Backup server | Larkfield R1 + LTO-8 library | 24-slot, SFP+ | Server closet | 200 | 2022-01-20 | 1 | In use | Stays; tapes on standing order |
| MPH-0154 | UPS | Powerhaven PH3000 | 2,700 W | Server closet | 200 | 2021-12-09 | 1 | In use | Batteries replaced 1/2025 |
| MPH-0168 | Camera | Vantry D4 | 4 MP indoor dome, PoE | Suite 200, yard, dock | 200/Yard | 2022-10-11 | 9 | In use |   |
| MPH-0169 | Camera recorder | Vantry N16 | 16-channel, 9 used, 21 days kept | Server closet | 200 | 2022-10-11 | 1 | In use | No per-camera license |
| MPH-0129 | Desk phone | Teams desk phone | PoE, 7 W | Front desk | 200 | 2021-02-03 | 1 | In use |   |
| Gone |   |   |   |   |   |   |   |   |   |
| MPH-0077 | Workstation | Larkfield T2 | 6-core, 32 GB | - | - | 2017-05-22 | 3 | Recycled | 10/2024 |
| MPH-0081 | Switch | 24-port unmanaged |   | - | - | 2017-08-30 | 1 | Recycled | 11/2023 |

**Sheet: Shelf stock**

| Spares on the shelf (new or tested good) |   |   |
|---|---|---|
| Counted 10/16/2026. All free to use in 210. |   |   |
| Item | Qty | Notes |
| Monitor, Brightmoor U27, 27 in 4K | 2 | From the 2025 order |
| Headset, USB, Teams | 3 |   |
| Webcam, 1080p USB | 2 |   |
| Teams desk phone, PoE, 7 W | 1 | Spare for front desk |
| Optic, Corvane SFP-10G-SR (multimode, LC) | 2 | New in bag |
| Cat 6 patch cord, 3 ft, blue | 25 |   |
| Cat 6 patch cord, 10 ft, gray | 14 |   |
| LC-LC fiber patch cord, OS2 single-mode, 2 m | 4 | Left over from ISP install |
| Keyboard / mouse set, USB | 4 |   |
| HDMI cable, 6 ft | 6 |   |
| Surge strip, 8-outlet | 7 |   |

**Sheet: Software licenses**

| Software we pay for |   |   |   |   |   |
|---|---|---|---|---|---|
| Product | License type | Own | In use | Paid through | Notes |
| Microsoft 365 Business Premium | Per person | 36 | 34 | 2027-06-30 | Includes Teams, Windows device management, Defender |
| Teams Rooms Basic | Per room, no charge | 25 | 1 |   | Suite 200 conference room |
| BathyBench | Floating (network), concurrent | 5 | 5 | 2027-06-30 | Halden customer 20417. On v5.4; support is current so v6 is included. License server runs on the GIS server |
| ArcGIS Pro, Standard | Named user | 4 | 4 | 2027-03-14 | Charting (3) + 1 PM |
| Acquisition software | USB key | 4 | 4 | 2027-02-28 | Boat kits |
| Corvane cloud management | Per device, 3 yr | 7 | 7 | 2026-11-28 | 2 switches, firewall, 4 APs. Renewal already ordered, PO 2231 |
| Backup software | Per server | 3 | 3 | 2027-01-31 | Pulls from any share on the network |

**Sheet: House rules**

| How we buy and build |   |
|---|---|
| 1 | Stay with the makes we already run (Corvane network, Stowell storage, Larkfield PCs, Powerhaven UPS, Vantry cameras, Confera rooms) unless they do not make what is needed. |
| 2 | Storage: RAID 6 plus a hot spare in the chassis. Plan to be no more than 80% full at the end of the period. One matching cold spare drive on the shelf. |
| 3 | New switches: at least 20% of each port type free on day one. Patch only the jacks in use. |
| 4 | Links between closets, between switches and to storage: two 10 Gb connections each. Copper DAC inside a rack, fiber optics between closets. |
| 5 | Optics and DACs must be the switch maker's own. |
| 6 | Every Corvane switch and AP needs its own cloud management license. We buy the 3-year term. |
| 7 | Each closet has a UPS that carries everything in the rack at full draw for 15 minutes and then shuts the storage down cleanly over the network. |
| 8 | Cat 6A patch cords, both ends, on anything running at 10 Gb. Cat 6 is fine for the rest. |
| 9 | PCs are bought with a 3-year warranty. No refurbished. |

## Suite\_210\_needs.docx

[Open the file](inputs/Suite_210_needs.docx) · Word document, 38 KB

#### Suite 210: what people need

Charlotte Stallworth. From walking around with everybody Nov 3 to 5. I wrote down what they told me, more or less in their words.

| Moving to 210   | People                             | Where                      |
|-----------------|------------------------------------|----------------------------|
| Data processing | 7 (5 now, 2 new hires start Jan 4) | Processing room, desks 1-7 |
| Charting        | 3                                  | Charting room, desks 1-3   |
| Equipment shop  | 2                                  | Shop                       |
| Conference room | Shared                             | Front corner               |

##### Luz Alvarez, data processing

- All seven of us go to BathyBench 6 the week we move in. The big Alaska jobs are running 2 to 3 billion soundings now and everybody takes a turn on them, so nobody can be on a machine that only does the small stuff.

- Everyone has it open all day. With five seats we can't have seven people working.

- Two 27-inch 4K screens each. Three of us have them already. The two on the old machines still have the little 24s.

- We work straight off the storage box, so it has to be fast from every desk. Copying a job down to the desktop over lunch is what we do now and it has to stop.

- All of 2026 and all of 2027 need to be on the new box at the same time. Anything older can stay on the old box. The job list with data sizes is in my spreadsheet. Count the signed and verbal jobs for 2027. Leave the proposals out.

- Desk 8 is for next year. Wire it, leave it empty.

- New hires need the usual headset and webcam.

##### Hannah Rahman, charting

- Our three desktops, screens and the plotter come with us. They are fine and the network speed we have now is fine. Finished charts stay on the GIS server.

- We do open BathyBench to check a finished surface before we chart it. Never more than one of us at a time, but it happens most days and we get bumped when the seats are full.

##### John Stephens, equipment shop

- When a boat comes in Friday afternoon I get two full 8 TB drives. I want to plug in both, walk away, and have them on the new storage by Saturday morning. Right now it goes through my laptop and takes all weekend.

- That needs its own PC on the bench. Doesn't have to be new. One of the machines Luz is getting rid of would do, with one of her old 24-inch screens.

- I set up acquisition PCs six at a time. I want six network jacks on the bench, kept off the office network until the machines are clean, and one screen and keyboard I can flip between all six. Another of the old 24s is fine, and there are keyboards on the shelf.

- Label printer comes over. The two of us stay on our laptops and Wi-Fi.

##### Richard Andrews, conference room

- Client reviews with up to ten at the table and the client on Teams. Same kind of setup as the room in 200, but that one is too small for this room.

- People at the far end have to be able to read the soundings on the screen.

- Anybody should be able to plug in a laptop at the table and show what they have.

##### Me, everything else

- Wi-Fi that works in every room. Same network names as 200.

- A phone by the door for deliveries.

- A camera on the suite door and one on John's storage cage, the same kind we have in 200 so they show up in the same app.

- The black and white copier from storage goes in the copy area.

- Email and Office for the two new people.

- Door locks and the alarm are the landlord's. Furniture and surge strips are done.

## Survey\_data\_volumes\_2026-27.xlsx

[Open the file](inputs/Survey_data_volumes_2026-27.xlsx) · Excel workbook, 8 KB

**Sheet: 2026 actual**

| 2026 season - data on the storage box by job |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Pulled from the R1208 share report 11/2/2026. GB are decimal (1 TB = 1,000 GB), same as the drive labels. Raw = as it comes off the boat; Processed = project folders, surfaces, exports. |   |   |   |   |   |   |
| Job | Project | Vessel | Sonar setup | Survey days | Raw GB | Processed GB |
| 26-003 | Tulalip Bay marina condition survey | R/V Wren | SB/SSS | 6 | 81 | 27 |
| 26-005 | Lower Duwamish post-dredge, reach 2 | R/V Wren | MB | 9 | 1034 | 371 |
| 26-006 | Port Angeles log pond | R/V Wren | MB | 7 | 868 | 262 |
| 26-009 | Skagit delta cable crossing | R/V Wren | MB | 11 | 1298 | 452 |
| 26-010 | Lake Union outfall inspection | R/V Wren | SB/SSS | 4 | 61 | 22 |
| 26-012 | Grays Harbor entrance, spring | M/V Tamsin Lee | DH | 12 | 2945 | 884 |
| 26-013 | Admiralty Inlet tidal site | M/V Tamsin Lee | MB+WC | 14 | 7924 | 966 |
| 26-014 | Commencement Bay habitat | R/V Wren | MB | 13 | 1573 | 533 |
| 26-017 | Ketchikan ferry terminal | M/V Tamsin Lee | DH | 15 | 3540 | 1155 |
| 26-018 | Sitka Sound approaches | M/V Tamsin Lee | DH | 26 | 6292 | 1976 |
| 26-019 | Hood Canal sill | R/V Wren | MB | 16 | 1888 | 624 |
| 26-021 | Chatham Strait seep study | M/V Tamsin Lee | MB+WC | 22 | 12188 | 1562 |
| 26-022 | Columbia R. bar, RM 3-9 | R/V Wren | MB | 18 | 2142 | 738 |
| 26-024 | Wrangell Narrows | M/V Tamsin Lee | DH | 17 | 4131 | 1241 |
| 26-025 | Lake Washington sediment caps | R/V Wren | SB/SSS | 19 | 259 | 97 |
| 26-027 | Bellingham shipping terminal | R/V Wren | MB | 12 | 1416 | 492 |
| 26-028 | Possession Sound cable route | R/V Wren | MB | 21 | 2583 | 819 |
| 26-030 | Elliott Bay seawall, fall | R/V Wren | SB/SSS | 8 | 114 | 41 |
|   | Total |   |   | 250 | 50337 | 12262 |
|   | Sonar setup codes |   |   |   |   |   |
|   | SB/SSS = single-beam and side-scan |   |   |   |   |   |
|   | MB = single-head multibeam |   |   |   |   |   |
|   | DH = dual-head multibeam |   |   |   |   |   |
|   | MB+WC = single-head multibeam with water column logged |   |   |   |   |   |

**Sheet: 2027 plan**

| 2027 season - planned work |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| L. Alvarez, updated 10/29/2026. Days are survey days only, no transit or weather. |   |   |   |   |   |   |
| Job | Project | Vessel | Sonar setup | Survey days | Status | When |
| 27-001 | Lower Duwamish post-dredge, reach 3 | R/V Wren | MB | 10 | Signed | Feb |
| 27-002 | Everett harbor maintenance dredge | R/V Wren | MB | 14 | Signed | Mar |
| 27-003 | Grays Harbor entrance, spring | M/V Tamsin Lee | DH | 12 | Signed | Apr |
| 27-004 | Admiralty Inlet tidal site, year 2 | M/V Tamsin Lee | MB+WC | 16 | Signed | Apr-May |
| 27-005 | Lake Washington sediment caps | R/V Wren | SB/SSS | 20 | Signed | May |
| 27-006 | Columbia R. bar, RM 3-9 | R/V Wren | MB | 18 | Signed | Jun |
| 27-007 | Icy Strait approaches | M/V Tamsin Lee | DH | 34 | Signed | Jun-Jul |
| 27-008 | Chatham Strait seep study, phase 2 | M/V Tamsin Lee | MB+WC | 36 | Signed | Jul-Aug |
| 27-009 | San Juan cable replacement | R/V Wren | MB | 24 | Verbal | Jul |
| 27-010 | Petersburg harbor and Frederick Sound | M/V Tamsin Lee | DH | 38 | Verbal | Aug-Sep |
| 27-011 | Hood Canal sill, repeat | R/V Wren | MB | 16 | Signed | Aug |
| 27-012 | Saratoga Passage gas seeps | M/V Tamsin Lee | MB+WC | 22 | Verbal | Sep-Oct |
| 27-013 | Possession Sound as-laid | R/V Wren | MB | 26 | Signed | Sep |
| 27-014 | Elliott Bay seawall, fall | R/V Wren | SB/SSS | 8 | Signed | Oct |
| 27-P1 | Willapa Bay shoals | R/V Wren | MB | 20 | Proposal | Oct |
| 27-P2 | Yakutat Bay | M/V Tamsin Lee | DH | 18 | Proposal | Oct-Nov |
