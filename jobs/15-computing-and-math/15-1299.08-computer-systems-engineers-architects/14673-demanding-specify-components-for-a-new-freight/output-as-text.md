# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## T214\_Component\_Schedule.xlsx

[Open the file](output/T214_Component_Schedule.xlsx) · Excel workbook, 180 KB

**Sheet: Summary**

| Terminal 214, Dallas South: component schedule |   |   |   |
|---|---|---|---|
| AFE 26-0417. For signature by Diana Yazzie. Issued 19 August 2026. Figures on this sheet are live. |   |   |   |
| Money |   |   | Where |
| Equipment, software, licences, support | 539364 |   | AFE total |
| Tax 8.25% and freight 2.0% | 55284.8 |   |   |
| Construction, one added dock enclosure | 9400 |   | ASI-07 option 7B |
| Total charged to AFE 26-0417 | 604048 |   |   |
| AFE limit | 605000 |   |   |
| Left under the limit | 951.521 |   |   |
| Check | Result | Figure | Where |
| Total inside the AFE | OK | 604048 | AFE total |
| Every item at the depot by 19 October | OK | 2026-10-12 | AFE total |
| Every one of 410 devices linked inside the limit | OK | 410 | Device assignment |
| Every switch: ports, 60 W ports, PoE on one supply | OK | 15 | W2 |
| 20% spare ports at every location | OK | 5 | W2 |
| 30 minutes of battery everywhere | OK | 41 | W3 |
| Dock enclosures inside 60 C | OK | 57.4698 | W3 |
| Recorders: cameras, write rate, storage in the busiest ten months | OK | 300 | W4 |
| Either host runs every VM | OK | 2 | W5 |
| Order list ties to the component schedule | OK | 539364 | By catalog no |
| Needs not met in full | Owner | Rank | Why |
| N-13, 60 minutes of battery at TR-1 | Arjun Nguyen | Should | The budget runs out here. TR-1 gets 41 minutes |
| N-15, second copy at HQ | Debra Armstrong | Should | The line to HQ cannot carry it |
| N-16, eight dock screens | Dwight Sanders | Could | No money, no drops, no heat rating |
| N-08, yard poles only | Debra Armstrong | Must | Met everywhere else. No catalog head end lists a second supply |
| Sheet |   |   | What it is for |
| Component schedule |   |   | The order. One line per catalog number per location |
| AFE total |   |   | Total with tax, freight and construction, and key dates |
| Device assignment |   |   | Where each of 410 devices connects: location, switch, port, recorder |
| Needs check |   |   | Each need, its status and the live figure |
| W1 to W6 |   |   | Workings: reach, ports and PoE, power and heat, video, servers, links and licences |
| Assumptions |   |   | How unclear points were read, supplier questions, items rejected |
| By catalog no |   |   | The same order added up by catalog number |
| Catalog, T187 hours |   |   | Source data the formulas read |

**Sheet: Component schedule**

| Component schedule |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One line per catalog number per location. Catalog and depot items only. Order exactly what is listed. Prices before tax and freight. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Depot lines are unreserved stock, claimed by signing this schedule (ordering note 5). New and depot stock of the same catalog number are on separate lines. Delivery point for all: Dallas depot. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Location | Category | Catalog no. | Description | Qty | Unit | Unit price | Extended price | Source | Lead time (weeks) | At depot by | Need served | What sets the quantity |
| 1 | Dock | Video | CV-D4 | 4 MP fixed camera, door view, -40 to 60 C | 148 | EA | 385 | 56980 | New order | 3 | 2026-09-21 | N-01 | One per door, 148 doors |
| 2 | Dock | Video | CV-M4 | 4-sensor overview camera, -40 to 60 C | 12 | EA | 1240 | 14880 | New order | 4 | 2026-09-28 | N-04 | V01 to V12 |
| 3 | Dock | Wireless | NL-AP755E | Wi-Fi 7 AP, external antenna, dust and wash rated, -40 to 65 C | 24 | EA | 1090 | 26160 | New order | 4 | 2026-09-28 | N-05 | AP-D01 to D24. Rated to 65 C |
| 4 | Dock | Wireless | NL-ANT-DK4 | Directional antenna kit for NL-AP755E, high ceiling | 24 | EA | 165 | 3960 | New order | 4 | 2026-09-28 | N-05 | Antenna kit, one per access point |
| 5 | Dock | Wireless | NL-LIC-AP-5 | AP management licence, 5 yr | 24 | EA | 310 | 7440 | New order | 0 | 2026-08-31 | N-05 | Required, one per access point |
| 6 | Dock | Optics and cables | PC-C6A-5 | Cat 6A patch cord, 5 ft | 208 | EA | 6.4 | 1331.2 | New order | 1 | 2026-09-07 | N-09 | Outlet to device: cameras, access points, clocks, door controllers, horns |
| 7 | Dock | Optics and cables | PC-C6A-10 | Cat 6A patch cord, 10 ft | 32 | EA | 8.9 | 284.8 | New order | 1 | 2026-09-07 | N-09 | Outlet to device: supervisor stands, dimensioners |
| 8 | Office | Video | CV-N3 | 3 MP interior mini-dome | 12 | EA | 295 | 3540 | New order | 3 | 2026-09-21 | N-04 | CAM-F01 to F12 |
| 9 | Office | Wireless | NL-AP750I | Wi-Fi 7 AP, internal antenna, 0 to 45 C | 10 | EA | 860 | 8600 | New order | 4 | 2026-09-28 | N-05 | AP-F01 to F10. Clip included |
| 10 | Office | Wireless | NL-LIC-AP-5 | AP management licence, 5 yr | 10 | EA | 310 | 3100 | New order | 0 | 2026-08-31 | N-05 | Required, one per access point |
| 11 | Office | Optics and cables | PC-C6A-5 | Cat 6A patch cord, 5 ft | 26 | EA | 6.4 | 166.4 | New order | 1 | 2026-09-07 | N-09 | Outlet to device: cameras, access points, door controllers |
| 12 | Office | Optics and cables | PC-C6A-10 | Cat 6A patch cord, 10 ft | 123 | EA | 8.9 | 1094.7 | New order | 1 | 2026-09-07 | N-09 | Outlet to device: desks, printers, conference units, kiosks |
| 13 | Yard | Video | CV-PTZ32 | 32x PTZ, heater, -50 to 60 C | 8 | EA | 2380 | 19040 | New order | 5 | 2026-10-05 | N-04 | One per pole |
| 14 | Yard | Video | CV-B4 | 4 MP outdoor bullet | 8 | EA | 465 | 3720 | New order | 3 | 2026-09-21 | N-04 | One per pole |
| 15 | Yard | Yard | NL-PF-RU90 | Powered-fiber remote unit, NEMA 4X, 2 PoE ports, surge protected | 8 | EA | 1120 | 8960 | New order | 6 | 2026-10-12 | N-04, N-07 | Pole unit, one per pole. Power from the UPS indoors |
| 16 | Yard | Yard | NL-PF-CBL | Hybrid cable, 2 x OS2 + 2 x 12 AWG, outdoor, per foot | 5700 | FT | 2.35 | 13395 | New order | 6 | 2026-10-12 | N-04, N-07 | Cut lengths: P1 450, P2 650, P3 850, P4 1,000, P5 400, P6 600, P7 800, P8 950 ft |
| 17 | Yard | Optics and cables | PC-C6A-10 | Cat 6A patch cord, 10 ft | 16 | EA | 8.9 | 142.4 | New order | 1 | 2026-09-07 | N-09 | Pole unit to camera |
| 18 | TR-1 | Core / aggregation | NL-A24X | 24-port 1G/10G SFP+ switch, 2 AC supplies included | 2 | EA | 8900 | 17800 | New order | 5 | 2026-10-05 | N-08 | CORE-A and CORE-B. Supplies and peer cable included |
| 19 | TR-1 | Switch licensing | NL-LIC-A-5 | Network Advantage, NL-A series, 5 yr | 2 | EA | 1450 | 2900 | New order | 0 | 2026-08-31 | N-08 | Required, one per core switch |
| 20 | TR-1 | Access switching | NL-C48U-E | 48-port 1G/2.5G 60 W PoE switch, stackable, 2 PSU bays, 1 module bay | 2 | EA | 0 | 0 | Depot | 3 work days | 2026-09-03 | N-05, N-09 | TR1-SW1, SW2: 60 W ports for 13 access points |
| 21 | TR-1 | Access switching | NL-PWR-1100 | 1100 W AC supply for NL-C48P/C48U | 4 | EA | 0 | 0 | Depot | 3 work days | 2026-09-03 | N-08 | In the box with each depot switch |
| 22 | TR-1 | Switch licensing | NL-LIC-C48-5 | Network Essentials, NL-C48, 5 yr | 2 | EA | 0 | 0 | Depot | 3 work days | 2026-09-03 | N-09 | In the box with each depot switch |
| 23 | TR-1 | Access switching | NL-C48P-E | 48-port 1G/2.5G PoE+ switch, stackable, 2 PSU bays, 1 module bay | 3 | EA | 4180 | 12540 | New order | 4 | 2026-09-28 | N-09, N-12 | TR1-SW3 to SW5. The fifth switch gives the 20% spare |
| 24 | TR-1 | Access switching | NL-PWR-750 | 750 W AC supply for NL-C24P/C48P | 6 | EA | 420 | 2520 | New order | 3 | 2026-09-21 | N-08 | Two per switch. One alone carries the PoE |
| 25 | TR-1 | Switch licensing | NL-LIC-C48-5 | Network Essentials, NL-C48, 5 yr | 3 | EA | 560 | 1680 | New order | 0 | 2026-08-31 | N-09 | Required, one per new switch |
| 26 | TR-1 | Access switching | NL-STK-50CM | Stack cable, 0.5 m | 5 | EA | 110 | 550 | New order | 2 | 2026-09-14 | N-08 | Ring, one per stack member |
| 27 | TR-1 | Access switching | NL-NM4X | 4 x 1G/10G SFP+ uplink module, NL-C24/C48 | 2 | EA | 980 | 1960 | New order | 3 | 2026-09-21 | N-08 | Uplink modules in SW1 and SW2 |
| 28 | TR-1 | Optics and cables | NL-SFP-10G-SR | 10GBASE-SR transceiver, LC, 0 to 70 C | 20 | EA | 0 | 0 | Depot | 3 work days | 2026-09-03 | N-08 | Stack and recorder links to the cores, both ends |
| 29 | TR-1 | Optics and cables | PC-LCMM-2M | Fiber patch cord, duplex LC-LC, OM4, 2 m | 10 | EA | 0 | 0 | Depot | 3 work days | 2026-09-03 | N-08 | One per SR link |
| 30 | TR-1 | Optics and cables | NL-DAC-3M | 10G SFP+ direct attach cable, 3 m, -20 to 75 C | 4 | EA | 55 | 220 | New order | 2 | 2026-09-14 | N-06, N-08 | Each host to both cores |
| 31 | TR-1 | Optics and cables | NL-SFP-10G-LR | 10GBASE-LR transceiver, LC, 0 to 70 C | 6 | EA | 235 | 1410 | New order | 2 | 2026-09-14 | N-08 | Core end: TR-2, TE-4, TE-3 |
| 32 | TR-1 | Optics and cables | NL-SFP-1G-LX | 1000BASE-LX transceiver, LC, 0 to 70 C | 6 | EA | 95 | 570 | New order | 2 | 2026-09-14 | N-04, N-08 | Guard booth uplinks and poles P1 to P4 |
| 33 | TR-1 | Optics and cables | PC-LCSM-2M | Fiber patch cord, duplex LC-LC, OS2, 2 m | 12 | EA | 14 | 168 | New order | 1 | 2026-09-07 | N-08 | Panel to core, one per OS2 link |
| 34 | TR-1 | Optics and cables | PC-C6A-5 | Cat 6A patch cord, 5 ft | 181 | EA | 6.4 | 1158.4 | New order | 1 | 2026-09-07 | N-09 | Panel to switch |
| 35 | TR-1 | Optics and cables | PC-C6A-10 | Cat 6A patch cord, 10 ft | 4 | EA | 8.9 | 35.6 | New order | 1 | 2026-09-07 | N-06, N-07 | UPS cards and cluster witness |
| 36 | TR-1 | Yard | NL-PF-HE8 | Powered-fiber head end, 8 channel, 1U | 1 | EA | 1850 | 1850 | New order | 6 | 2026-10-12 | N-04, N-07 | Head end for poles P1 to P4 |
| 37 | TR-1 | Video | CV-REC24 | Recording server, 24 drive bays, RAID controller, OS embedded, 2 x 10G, 2 AC supplies | 4 | EA | 14400 | 57600 | New order | 5 | 2026-10-05 | N-02, N-03 | REC-1 to REC-3, and REC-F for failover |
| 38 | TR-1 | Video | CV-HDD20 | 20 TB surveillance-class drive for CV-REC24 | 74 | EA | 435 | 32190 | New order | 4 | 2026-09-28 | N-02, N-03 | 23 in each recorder and 5 in the failover recorder |
| 39 | TR-1 | Servers | HX-740 | 2-socket host, 16 DIMM slots, 12 NVMe bays, 2 x 25G + 2 x 10G, 2 AC supplies, rails | 2 | EA | 4150 | 8300 | New order | 4 | 2026-09-28 | N-06 | HOST-1 and HOST-2 |
| 40 | TR-1 | Servers | HX-CPU16 | 16-core processor for HX-740 | 4 | EA | 1480 | 5920 | New order | 4 | 2026-09-28 | N-06 | Two per host |
| 41 | TR-1 | Servers | HX-DIMM32 | 32 GB RDIMM | 32 | EA | 265 | 8480 | New order | 3 | 2026-09-21 | N-06 | 16 per host, all channels filled |
| 42 | TR-1 | Servers | HX-NVME38 | 3.84 TB NVMe, read-intensive | 8 | EA | 690 | 5520 | New order | 3 | 2026-09-21 | N-06 | Four per host |
| 43 | TR-1 | Servers | HX-BOOT | Mirrored boot module, HX-740 | 2 | EA | 340 | 680 | New order | 3 | 2026-09-21 | N-06 | One per host |
| 44 | TR-1 | Servers | HX-CARE5 | 4-hour on-site support, HX-740, 5 yr | 2 | EA | 1180 | 2360 | New order | 0 | 2026-08-31 | N-06 | Required on production hosts |
| 45 | TR-1 | Optics and cables | NL-DAC25-2M | 25G SFP28 direct attach cable, 2 m | 2 | EA | 78 | 156 | New order | 2 | 2026-09-14 | N-06 | Host to host, storage mirror, two paths |
| 46 | TR-1 | Software | WS25-DC-16 | Windows Server 2025 Datacenter, 16-core pack with SA | 4 | PK | 6155 | 24620 | New order | 0 | 2026-08-31 | N-06 | 32 cores a host, two hosts |
| 47 | TR-1 | Servers | HX-MINI | Mini PC, fanless, Linux, 2 x 1G | 1 | EA | 640 | 640 | New order | 2 | 2026-09-14 | N-06 | Cluster witness on site |
| 48 | TR-1 | Power | HV-5000RT | 5000 VA / 4500 W online UPS, 208 V, L6-30P, VRLA, 0 to 40 C | 3 | EA | 3950 | 11850 | New order | 4 | 2026-09-28 | N-07, N-08 | UPS-A, B and C |
| 49 | TR-1 | Power | HV-5000BP | Battery pack for HV-5000RT | 3 | EA | 1420 | 4260 | New order | 4 | 2026-09-28 | N-07 | One pack per UPS |
| 50 | TR-1 | Power | HV-NMC | UPS network management card, all HV models | 3 | EA | 260 | 780 | New order | 2 | 2026-09-14 | N-07 | One card per UPS. Starts the ordered server shutdown |
| 51 | TR-2 | Access switching | NL-C48U-E | 48-port 1G/2.5G 60 W PoE switch, stackable, 2 PSU bays, 1 module bay | 2 | EA | 0 | 0 | Depot | 3 work days | 2026-09-03 | N-05, N-09 | TR2-SW1, SW2: 60 W ports for 11 access points |
| 52 | TR-2 | Access switching | NL-PWR-1100 | 1100 W AC supply for NL-C48P/C48U | 4 | EA | 0 | 0 | Depot | 3 work days | 2026-09-03 | N-08 | In the box with each depot switch |
| 53 | TR-2 | Switch licensing | NL-LIC-C48-5 | Network Essentials, NL-C48, 5 yr | 2 | EA | 0 | 0 | Depot | 3 work days | 2026-09-03 | N-09 | In the box with each depot switch |
| 54 | TR-2 | Access switching | NL-C48P-E | 48-port 1G/2.5G PoE+ switch, stackable, 2 PSU bays, 1 module bay | 1 | EA | 4180 | 4180 | New order | 4 | 2026-09-28 | N-09 | TR2-SW3 |
| 55 | TR-2 | Access switching | NL-PWR-750 | 750 W AC supply for NL-C24P/C48P | 2 | EA | 420 | 840 | New order | 3 | 2026-09-21 | N-08 | Two per switch. One alone carries the PoE |
| 56 | TR-2 | Switch licensing | NL-LIC-C48-5 | Network Essentials, NL-C48, 5 yr | 1 | EA | 560 | 560 | New order | 0 | 2026-08-31 | N-09 | Required |

… (73 more rows in the original file)

**Sheet: AFE total**

| Total in AFE terms |   |   |
|---|---|---|
| Tax and freight are figured on purchased lines at contract price. Construction is entered as quoted. Depot items move at no charge. |   |   |
| Item | Amount | Basis |
| Equipment, software, licences and support, contract price | 539364 | Component schedule |
| Texas state and local sales tax, 8.25% | 44497.5 | AFE: on every purchased line |
| Inbound freight, 2.0% | 10787.3 | AFE: on every purchased line |
| Equipment, tax and freight | 594648 |   |
| Construction: ASI-07 option 7B, one added enclosure (TE-4) | 9400 | As quoted, no added tax or freight. Options 7A and 7C are not used |
| Total charged to AFE 26-0417 | 604048 |   |
| AFE limit | 605000 | Approved 12 May 2026. An overrun goes to the 18 November committee, two days after opening |
| Left under the limit | 951.521 |   |
| Inside the limit | OK |   |
| Dates |   |   |
| Purchase orders released | 2026-08-31 | AFE condition 2, one batch |
| Last day at the Dallas depot | 2026-10-19 | N-11 and AFE condition 3 |
| Latest receipt on this schedule | 2026-10-12 | Component schedule |
| All equipment at the depot on time | OK |   |
| Longest lead time that would still arrive (weeks) | 7 | Anything above this is not orderable: NL-C48U-E new (14), NL-A48X (8) |
| Left out, and what it would cost |   |   |
| Item | Tax and freight in | Total if added |
| N-13: second battery pack on each TR-1 UPS | 4696.65 | 608745 |
| N-15: recorders and drives at HQ | 77362.4 | 681411 |
| N-16: eight dock screens, players, mounts | 14861.7 | 618910 |
| Depot stock used: contract value avoided |   |   |
| Catalog no. | Value before tax | Quantity |
| NL-C48U-E | 31800 | 4 |
| NL-PWR-1100 | 5120 | 8 |
| NL-LIC-C48-5 | 2240 | 4 |
| NL-SFP-10G-SR | 3190 | 22 |
| PC-LCMM-2M | 224 | 14 |
| Total | 42574 |   |
| What the money buys, contract price before tax and freight |   |   |
| Group | Amount | Share |
| Cameras, recorders, video software | 240680 | 0.4462 |
| Switches, core, switch licences, optics, cords | 104489 | 0.1937 |
| Wireless | 50430 | 0.0935 |
| Yard pole power and fiber | 26055 | 0.0483 |
| UPS and batteries | 38930 | 0.0722 |
| Servers and Windows licences | 56520 | 0.1048 |
| On-site spares | 22260 | 0.0413 |
| Total | 539364 | OK |

**Sheet: Device assignment**

| Device assignment |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every device on Device Schedule r5 and where it connects. 410 devices. Replaces the Home room (r5) column. Run length formula is T-001 general note 2. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Yard cameras reach the LAN by powered fiber: pole unit, head end in TR-1 or TR-2, then CORE-A or CORE-B (TR-1) or the uplink modules of TR2-SW1 and TR2-SW2 (TR-2). Their run is the cable, limit 1,000 ft at 90 W. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Device ID | Type | Level | X (ft) | Y (ft) | PoE class | Max draw (W) | Link | Furnished by | Home room (r5) | Connects at | Switch or head end | Port | Run (ft) | Limit (ft) | Reach |
| CAM-D001 | Door camera | Dock | 116 | 120 | 3 | 11.8 | 1G | CTF IT | TR-1 | TR-1 | TR1-SW3 | 6 | 172 | 295 | OK |
| CAM-D002 | Door camera | Dock | 128 | 120 | 3 | 11.8 | 1G | CTF IT | TR-1 | TR-1 | TR1-SW4 | 6 | 184 | 295 | OK |
| CAM-D003 | Door camera | Dock | 140 | 120 | 3 | 11.8 | 1G | CTF IT | TR-1 | TR-1 | TR1-SW5 | 6 | 196 | 295 | OK |
| CAM-D004 | Door camera | Dock | 152 | 120 | 3 | 11.8 | 1G | CTF IT | TR-1 | TR-1 | TR1-SW3 | 7 | 208 | 295 | OK |
| CAM-D005 | Door camera | Dock | 164 | 120 | 3 | 11.8 | 1G | CTF IT | TR-1 | TR-1 | TR1-SW4 | 7 | 220 | 295 | OK |
| CAM-D006 | Door camera | Dock | 176 | 120 | 3 | 11.8 | 1G | CTF IT | TR-1 | TR-1 | TR1-SW5 | 7 | 232 | 295 | OK |
| CAM-D007 | Door camera | Dock | 188 | 120 | 3 | 11.8 | 1G | CTF IT | TR-1 | TR-1 | TR1-SW3 | 8 | 244 | 295 | OK |
| CAM-D008 | Door camera | Dock | 200 | 120 | 3 | 11.8 | 1G | CTF IT | TR-1 | TR-1 | TR1-SW4 | 8 | 256 | 295 | OK |
| CAM-D009 | Door camera | Dock | 212 | 120 | 3 | 11.8 | 1G | CTF IT | TR-1 | TR-1 | TR1-SW5 | 8 | 268 | 295 | OK |
| CAM-D010 | Door camera | Dock | 224 | 120 | 3 | 11.8 | 1G | CTF IT | TR-1 | TR-1 | TR1-SW3 | 9 | 280 | 295 | OK |
| CAM-D011 | Door camera | Dock | 236 | 120 | 3 | 11.8 | 1G | CTF IT | TR-2 | TR-2 | TR2-SW2 | 9 | 284 | 295 | OK |
| CAM-D012 | Door camera | Dock | 248 | 120 | 3 | 11.8 | 1G | CTF IT | TR-2 | TR-2 | TR2-SW3 | 9 | 272 | 295 | OK |
| CAM-D013 | Door camera | Dock | 260 | 120 | 3 | 11.8 | 1G | CTF IT | TR-2 | TR-2 | TR2-SW2 | 10 | 260 | 295 | OK |
| CAM-D014 | Door camera | Dock | 272 | 120 | 3 | 11.8 | 1G | CTF IT | TR-2 | TR-2 | TR2-SW3 | 10 | 248 | 295 | OK |
| CAM-D015 | Door camera | Dock | 284 | 120 | 3 | 11.8 | 1G | CTF IT | TR-2 | TR-2 | TR2-SW1 | 9 | 236 | 295 | OK |
| CAM-D016 | Door camera | Dock | 296 | 120 | 3 | 11.8 | 1G | CTF IT | TR-2 | TR-2 | TR2-SW2 | 11 | 224 | 295 | OK |
| CAM-D017 | Door camera | Dock | 308 | 120 | 3 | 11.8 | 1G | CTF IT | TR-2 | TR-2 | TR2-SW1 | 10 | 212 | 295 | OK |
| CAM-D018 | Door camera | Dock | 320 | 120 | 3 | 11.8 | 1G | CTF IT | TR-2 | TR-2 | TR2-SW2 | 12 | 200 | 295 | OK |
| CAM-D019 | Door camera | Dock | 332 | 120 | 3 | 11.8 | 1G | CTF IT | TR-2 | TR-2 | TR2-SW3 | 11 | 188 | 295 | OK |
| CAM-D020 | Door camera | Dock | 344 | 120 | 3 | 11.8 | 1G | CTF IT | TR-2 | TR-2 | TR2-SW1 | 11 | 176 | 295 | OK |
| CAM-D021 | Door camera | Dock | 356 | 120 | 3 | 11.8 | 1G | CTF IT | TR-2 | TR-2 | TR2-SW2 | 13 | 164 | 295 | OK |
| CAM-D022 | Door camera | Dock | 368 | 120 | 3 | 11.8 | 1G | CTF IT | TR-2 | TR-2 | TR2-SW1 | 12 | 152 | 295 | OK |
| CAM-D023 | Door camera | Dock | 380 | 120 | 3 | 11.8 | 1G | CTF IT | TR-2 | TR-2 | TR2-SW2 | 14 | 140 | 295 | OK |
| CAM-D024 | Door camera | Dock | 392 | 120 | 3 | 11.8 | 1G | CTF IT | TR-2 | TR-2 | TR2-SW3 | 12 | 128 | 295 | OK |
| CAM-D025 | Door camera | Dock | 404 | 120 | 3 | 11.8 | 1G | CTF IT | TR-2 | TR-2 | TR2-SW1 | 13 | 116 | 295 | OK |
| CAM-D026 | Door camera | Dock | 416 | 120 | 3 | 11.8 | 1G | CTF IT | TR-2 | TR-2 | TR2-SW2 | 15 | 104 | 295 | OK |
| CAM-D027 | Door camera | Dock | 428 | 120 | 3 | 11.8 | 1G | CTF IT | TR-2 | TR-2 | TR2-SW3 | 13 | 108 | 295 | OK |
| CAM-D028 | Door camera | Dock | 440 | 120 | 3 | 11.8 | 1G | CTF IT | TR-2 | TR-2 | TR2-SW1 | 14 | 120 | 295 | OK |
| CAM-D029 | Door camera | Dock | 452 | 120 | 3 | 11.8 | 1G | CTF IT | TR-2 | TR-2 | TR2-SW2 | 16 | 132 | 295 | OK |
| CAM-D030 | Door camera | Dock | 464 | 120 | 3 | 11.8 | 1G | CTF IT | TR-2 | TR-2 | TR2-SW1 | 15 | 144 | 295 | OK |
| CAM-D031 | Door camera | Dock | 476 | 120 | 3 | 11.8 | 1G | CTF IT | TR-2 | TR-2 | TR2-SW2 | 17 | 156 | 295 | OK |
| CAM-D032 | Door camera | Dock | 488 | 120 | 3 | 11.8 | 1G | CTF IT | TR-2 | TR-2 | TR2-SW3 | 14 | 168 | 295 | OK |
| CAM-D033 | Door camera | Dock | 500 | 120 | 3 | 11.8 | 1G | CTF IT | TR-2 | TR-2 | TR2-SW1 | 16 | 180 | 295 | OK |
| CAM-D034 | Door camera | Dock | 512 | 120 | 3 | 11.8 | 1G | CTF IT | TR-2 | TR-2 | TR2-SW2 | 18 | 192 | 295 | OK |
| CAM-D035 | Door camera | Dock | 524 | 120 | 3 | 11.8 | 1G | CTF IT | TR-2 | TR-2 | TR2-SW1 | 17 | 204 | 295 | OK |
| CAM-D036 | Door camera | Dock | 536 | 120 | 3 | 11.8 | 1G | CTF IT | TR-2 | TR-2 | TR2-SW3 | 15 | 216 | 295 | OK |
| CAM-D037 | Door camera | Dock | 548 | 120 | 3 | 11.8 | 1G | CTF IT | TR-2 | TR-2 | TR2-SW2 | 19 | 228 | 295 | OK |
| CAM-D038 | Door camera | Dock | 560 | 120 | 3 | 11.8 | 1G | CTF IT | TR-2 | TR-2 | TR2-SW1 | 18 | 240 | 295 | OK |
| CAM-D039 | Door camera | Dock | 572 | 120 | 3 | 11.8 | 1G | CTF IT | TR-2 | TR-2 | TR2-SW2 | 20 | 252 | 295 | OK |
| CAM-D040 | Door camera | Dock | 584 | 120 | 3 | 11.8 | 1G | CTF IT | TR-2 | TR-2 | TR2-SW3 | 16 | 264 | 295 | OK |
| CAM-D041 | Door camera | Dock | 596 | 120 | 3 | 11.8 | 1G | CTF IT | TR-2 | TR-2 | TR2-SW1 | 19 | 276 | 295 | OK |
| CAM-D042 | Door camera | Dock | 608 | 120 | 3 | 11.8 | 1G | CTF IT | TR-2 | TR-2 | TR2-SW2 | 21 | 288 | 295 | OK |
| CAM-D043 | Door camera | Dock | 620 | 120 | 3 | 11.8 | 1G | CTF IT | TR-3 | TE-4 | TE4-SW3 | 5 | 130 | 295 | OK |
| CAM-D044 | Door camera | Dock | 632 | 120 | 3 | 11.8 | 1G | CTF IT | TR-3 | TE-4 | TE4-SW3 | 6 | 118 | 295 | OK |
| CAM-D045 | Door camera | Dock | 644 | 120 | 3 | 11.8 | 1G | CTF IT | TR-3 | TE-4 | TE4-SW1 | 5 | 106 | 295 | OK |
| CAM-D046 | Door camera | Dock | 656 | 120 | 3 | 11.8 | 1G | CTF IT | TR-3 | TE-4 | TE4-SW2 | 5 | 106 | 295 | OK |
| CAM-D047 | Door camera | Dock | 668 | 120 | 3 | 11.8 | 1G | CTF IT | TR-3 | TE-4 | TE4-SW3 | 7 | 118 | 295 | OK |
| CAM-D048 | Door camera | Dock | 680 | 120 | 3 | 11.8 | 1G | CTF IT | TR-3 | TE-4 | TE4-SW1 | 6 | 130 | 295 | OK |
| CAM-D049 | Door camera | Dock | 692 | 120 | 3 | 11.8 | 1G | CTF IT | TR-3 | TE-4 | TE4-SW2 | 6 | 142 | 295 | OK |
| CAM-D050 | Door camera | Dock | 704 | 120 | 3 | 11.8 | 1G | CTF IT | TR-3 | TE-4 | TE4-SW3 | 8 | 154 | 295 | OK |
| CAM-D051 | Door camera | Dock | 716 | 120 | 3 | 11.8 | 1G | CTF IT | TR-3 | TE-4 | TE4-SW1 | 7 | 166 | 295 | OK |
| CAM-D052 | Door camera | Dock | 728 | 120 | 3 | 11.8 | 1G | CTF IT | TR-3 | TE-4 | TE4-SW2 | 7 | 178 | 295 | OK |
| CAM-D053 | Door camera | Dock | 740 | 120 | 3 | 11.8 | 1G | CTF IT | TR-3 | TE-4 | TE4-SW3 | 9 | 190 | 295 | OK |
| CAM-D054 | Door camera | Dock | 752 | 120 | 3 | 11.8 | 1G | CTF IT | TR-3 | TE-4 | TE4-SW1 | 8 | 202 | 295 | OK |
| CAM-D055 | Door camera | Dock | 764 | 120 | 3 | 11.8 | 1G | CTF IT | TR-3 | TE-4 | TE4-SW2 | 8 | 214 | 295 | OK |
| CAM-D056 | Door camera | Dock | 776 | 120 | 3 | 11.8 | 1G | CTF IT | TR-3 | TE-4 | TE4-SW3 | 10 | 226 | 295 | OK |

… (354 more rows and more columns in the original file)

**Sheet: Needs check**

| Needs check |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Each need in register r3, how this schedule serves it, and the live result. |   |   |   |   |   |   |
| Need | What it asks (short form, register governs) | Owner | Rank | Status | How this schedule serves it | Live figure |
| N-01 | Camera view of every door, 15 fps, when open | Bernice Guerrero | Must | Met | 148 CV-D4 at 4 MP, 15 fps, recording on door contact. | 148 of 148 doors linked |
| N-02 | Door recordings kept for the tariff claim period | Bernice Guerrero | Must | Met | Nine months is up to 276 days. 24 more cover transit and late filing. Three recorders, 23 drives each. | 300 days, 3 of 3 recorders OK |
| N-03 | No gap if a recorder fails | Bernice Guerrero | Must | Met | REC-F in its own chassis, with the site failover licence. | OK |
| N-04 | Other cameras continuous, 30 days, yard day and night | Debra Armstrong | Must | Met | 42 cameras. Yard poles get power and data from indoors on powered fiber, because the pole light circuit is 277 V and off by day. | 30 days |
| N-05 | Wireless everywhere, all radios on | Dwight Sanders | Must | Met | 35 access points, each on a 60 W port. | 35 of 35 on 60 W ports |
| N-06 | Work goes on with both WANs down and one host failed | Arjun Nguyen | Must | Met | Two hosts, each able to run all 16 VMs. Witness on site, not at HQ. | 3 of 3 host tests OK |
| N-07 | 30 minutes on battery everywhere | Dwight Sanders | Must | Met | UPS at every location. Poles are fed from the TR-1 and TR-2 UPS. | TR-1 41, TR-2 52, TE-4 42, TE-3 42, gate 51 min |
| N-08 | One failed supply or uplink stops no device | Debra Armstrong | Must | Met, except yard poles | Two supplies and two uplinks on every switch, recorder, host and core. Exception: a powered-fiber head end lists one supply, and a pole has one fiber pair. A failed head end takes four poles (8 cameras) down. The catalog has no unit that avoids this. Each dock enclosure has one UPS ahead of both … | 15 of 15 switches OK |
| N-09 | Every link meets the cabling standard | Infrastructure Engineering | Must | Met | Every drop is inside 295 ft. Needs TE-4. | 410 of 410 OK |
| N-10 | Inside temperature rating on a design day | Infrastructure Engineering | Must | Met | Hardened switches, lithium UPS and heat-rated optics in the dock enclosures. | 57.5 C inside, limit 60 |
| N-11 | At the depot by 19 October 2026 | Roy Mitchell | Must | Met | Longest lead time is six weeks from 31 August. | 12 Oct 2026 |
| N-12 | 20% spare ports | Infrastructure Engineering | Should | Met | All five locations. | 5 of 5 locations |
| N-13 | 60 minutes of battery at TR-1 | Arjun Nguyen | Should | Not met | One pack per UPS. 60 minutes needs three more packs, which would put the total over the AFE. They can be added later without construction. | 41 min |
| N-14 | On-site spares | Infrastructure Engineering | Should | Met | In full, with licences for the spare switches. | 20 lines |
| N-15 | Second copy of door recordings at HQ | Debra Armstrong | Should | Not met | The line to HQ cannot carry the daily copy at any retention, and HQ has no recorder room. | 287 Mbps wanted, 130 free |
| N-16 | Eight dock screens | Dwight Sanders | Could | Not met | No money left, no drops on the schedule, no heat rating for the screen. | \$14,862 |

**Sheet: W1 Reach**

| W1 Reach: which drops each location can serve |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Blue figures are inputs from the source named. Black figures are formulas. |   |   |   |   |   |   |
| Rules |   |   |   |   |   |   |
| Spine tray, Y (ft) | 60 | T-001 general note 2 |   |   |   |   |
| Allowance for riser, drop, slack, terminations (ft) | 40 | T-001 general note 2 |   |   |   |   |
| Permanent link limit, 90 m in feet | 295 | Cabling standard, 90 m permanent link. T-001 note 9 tests each drop as a permanent link |   |   |   |   |
| Locations that take building drops |   |   |   |   |   |   |
| Location | Column line | X (ft) | Devices | Longest run (ft) | Result | Source |
| TR-1 | office | 44 | 181 | 280 | OK | T-601 |
| TR-2 | between 9 and 10 | 420 | 106 | 288 | OK | T-601 |
| TE-4 | 14 | 650 | 50 | 255 | OK | ASI-07 option 7B, requested in the memo. Line 14 is X = 650 |
| TE-3 | 20 | 950 | 52 | 238 | OK | ASI-07 item 2, not moved |
| East end: why the enclosure drawing in ASI-07 is not enough |   |   |   |   |   |   |
| 107 drops that r5 sends to TR-3 | Enclosure X (ft) | Out of reach, all | Out of reach after TR-2 takes 5 | Door cameras out of reach | Longest run (ft) | Reading |
| One box at line 20, as ASI-07 draws it | 950 | 35 | 30 | 24 | 430 | 24 door cameras have no legal link. Fails N-01 and N-09. |
| One box at line 17, as Dwight Sanders asks | 800 | 0 | 0 | 0 | 295 | Reach is fine, to the foot. It fails on load and heat, see W3. |
| One box at line 14 alone | 650 | 40 | 40 | 26 | 445 | Cannot reach the far east doors. |
| Two boxes, lines 14 and 20, as scheduled | 650 and 950 | 0 | 0 | 0 | 285 | Every drop is inside the limit. |
| Yard poles: powered-fiber cable |   |   |   |   |   |   |
| Pole | Fed from | Raceway (ft) | Order length (ft) | 90 W limit (ft) | Result | Note |
| P1 | TR-1 | 410 | 450 | 1000 | OK | T-102 site table. Cable comes in 50 ft steps. |
| P2 | TR-1 | 640 | 650 | 1000 | OK |   |
| P3 | TR-1 | 815 | 850 | 1000 | OK |   |
| P4 | TR-1 | 960 | 1000 | 1000 | OK |   |
| P5 | TR-2 | 380 | 400 | 1000 | OK |   |
| P6 | TR-2 | 560 | 600 | 1000 | OK |   |
| P7 | TR-2 | 790 | 800 | 1000 | OK |   |
| P8 | TR-2 | 930 | 950 | 1000 | OK |   |
| Total |   | 5485 | 5700 |   |   |   |
| 90 W is needed: the PTZ is class 6 (60 W port) and the fixed camera is class 3 (30 W port). The pole light feed is 277 V and is off in daylight, so it cannot feed the pole-top switch kit. |   |   |   |   |   |   |
| Fiber strands, TR-1 to TR-2 (24 installed) |   |   |   |   |   |   |
| Use | Links | Strands |   |   |   |   |
| TR-2 uplinks to CORE-A and CORE-B | 2 | 4 |   |   |   |   |
| TE-4 uplinks, cross-connected in TR-2 | 2 | 4 |   |   |   |   |
| TE-3 uplinks, cross-connected in TR-2 | 2 | 4 |   |   |   |   |
| Total against 24 | 6 | 12 | OK |   |   |   |

**Sheet: W2 Ports and PoE**

| W2 Ports and PoE |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Device counts and PoE come from the Device assignment sheet. Data sheet extracts 1 to 3. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PoE class |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Class | Set aside at switch (W) | Most at device (W) | Cable factor |   |   |   |   |   |   |   |   |   |   |   |
| 2 | 7 | 6.49 | 1.0786 |   |   |   |   |   |   |   |   |   |   |   |
| 3 | 15.4 | 12.95 | 1.1892 |   |   |   |   |   |   |   |   |   |   |   |
| 4 | 30 | 25.5 | 1.1765 |   |   |   |   |   |   |   |   |   |   |   |
| 6 | 60 | 51 | 1.1765 |   |   |   |   |   |   |   |   |   |   |   |
| none | 0 | 1 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| IEEE 802.3 class values. The switch reserves the first figure. Load at the port is the schedule draw times the cable factor, the worst case over a full-length drop. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Switch models |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Model | Ports | 60 W ports | Own draw (W) | PoE, one supply (W) | Supply efficiency | Supply |   |   |   |   |   |   |   |   |
| NL-C48U-E | 48 | 48 | 150 | 900 | 0.9 | 2 x NL-PWR-1100 |   |   |   |   |   |   |   |   |
| NL-C48P-E | 48 | 0 | 110 | 560 | 0.9 | 2 x NL-PWR-750 |   |   |   |   |   |   |   |   |
| NL-IE24P | 24 | 4 | 45 | 400 | 0.9 | 2 x NL-IEPSU-480 |   |   |   |   |   |   |   |   |
| NL-C12P | 12 | 4 | 15 | 240 | 0.9 | Internal plus NL-C12-PSU2 |   |   |   |   |   |   |   |   |
| PoE is sized on the one-supply figure, so a failed supply drops no device. The NL-C12P efficiency is taken as 90%, the extract does not give it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Switch by switch |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Switch | Location | Model | Ports | Scheduled devices | UPS cards, witness | Ports used | 60 W devices | 60 W ports | PoE set aside (W) | PoE, one supply (W) | Result | PoE load (W) | Input power (W) | Heat in the room (W) |
| TR1-SW1 | TR-1 | NL-C48U-E | 48 | 36 | 0 | 36 | 7 | 48 | 625.8 | 900 | OK | 532.545 | 758.383 | 225.838 |
| TR1-SW2 | TR-1 | NL-C48U-E | 48 | 36 | 0 | 36 | 6 | 48 | 606.4 | 900 | OK | 514.621 | 738.468 | 223.847 |
| TR1-SW3 | TR-1 | NL-C48P-E | 48 | 36 | 2 | 38 | 0 | 0 | 400.6 | 560 | OK | 347.206 | 508.006 | 160.801 |
| TR1-SW4 | TR-1 | NL-C48P-E | 48 | 37 | 1 | 38 | 0 | 0 | 399.2 | 560 | OK | 347.988 | 508.876 | 160.888 |
| TR1-SW5 | TR-1 | NL-C48P-E | 48 | 36 | 1 | 37 | 0 | 0 | 399.2 | 560 | OK | 343.871 | 504.301 | 160.43 |
| TR2-SW1 | TR-2 | NL-C48U-E | 48 | 34 | 1 | 35 | 6 | 48 | 803.6 | 900 | OK | 696.712 | 940.791 | 244.079 |
| TR2-SW2 | TR-2 | NL-C48U-E | 48 | 35 | 1 | 36 | 5 | 48 | 797.4 | 900 | OK | 695.207 | 939.119 | 243.912 |
| TR2-SW3 | TR-2 | NL-C48P-E | 48 | 37 | 0 | 37 | 0 | 0 | 493.4 | 560 | OK | 432.324 | 602.582 | 170.258 |
| TE4-SW1 | TE-4 | NL-IE24P | 24 | 15 | 1 | 16 | 2 | 4 | 349.4 | 400 | OK | 300.445 | 383.828 | 83.3828 |
| TE4-SW2 | TE-4 | NL-IE24P | 24 | 15 | 0 | 15 | 2 | 4 | 341 | 400 | OK | 295.188 | 377.987 | 82.7987 |
| TE4-SW3 | TE-4 | NL-IE24P | 24 | 20 | 0 | 20 | 1 | 4 | 334.8 | 400 | OK | 296.036 | 378.929 | 82.8929 |
| TE3-SW1 | TE-3 | NL-IE24P | 24 | 17 | 1 | 18 | 2 | 4 | 334 | 400 | OK | 289.148 | 371.275 | 82.1275 |
| TE3-SW2 | TE-3 | NL-IE24P | 24 | 15 | 0 | 15 | 2 | 4 | 334.8 | 400 | OK | 292.713 | 375.236 | 82.5237 |
| TE3-SW3 | TE-3 | NL-IE24P | 24 | 20 | 0 | 20 | 1 | 4 | 333.4 | 400 | OK | 291.143 | 373.492 | 82.3492 |
| GB-SW1 | Guard booth | NL-C12P | 12 | 5 | 1 | 6 | 1 | 4 | 127 | 240 | OK | 113.687 | 142.986 | 29.2986 |
| 20% spare ports (N-12), counted on the devices connected at opening |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Location | Switches | Ports | Scheduled devices | Ports wanted at 120% | Result | Spare on devices | Free after UPS cards and witness | PoE set aside (W) | PoE, one supply (W) | Result |   |   |   |   |
| TR-1 | 5 | 240 | 181 | 218 | OK | 0.326 | 55 | 2431.2 | 3480 | OK |   |   |   |   |
| TR-2 | 3 | 144 | 106 | 128 | OK | 0.3585 | 36 | 2094.4 | 2360 | OK |   |   |   |   |
| TE-4 | 3 | 72 | 50 | 60 | OK | 0.44 | 21 | 1025.2 | 1200 | OK |   |   |   |   |
| TE-3 | 3 | 72 | 52 | 63 | OK | 0.3846 | 19 | 1002.2 | 1200 | OK |   |   |   |   |
| Guard booth | 1 | 12 | 5 | 6 | OK | 1.4 | 6 | 127 | 240 | OK |   |   |   |   |
| TR-1 with four switches would have 192 ports for 181 devices: 6% spare. The fifth switch is what N-12 costs there. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| East end: switches needed for 102 devices |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test |   |   | Devices or W | Per switch | Switches |   |   |   |   |   |   |   |   |   |
| Ports with 20% spare |   |   | 123 | 24 | 6 |   |   |   |   |   |   |   |   |   |
| PoE set aside (W) |   |   | 2027.4 | 400 | 6 |   |   |   |   |   |   |   |   |   |

**Sheet: W3 Power and heat**

| W3 Power, battery, heat |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Battery is read at the next higher load row in the maker's table, never interpolated. Data sheet extracts 8, ASI-07, T-601. |   |   |   |   |   |   |   |
| Maker's battery tables, minutes |   |   |   |   |   |   |   |
| HV-5000RT load (W) | No pack | 1 pack | 2 packs | 3 packs |   |   |   |
| 2000 | 19 | 52 | 84 | 116 |   |   |   |
| 2500 | 14 | 41 | 67 | 93 |   |   |   |
| 3000 | 11 | 34 | 55 | 77 |   |   |   |
| 3200 | 10 | 32 | 52 | 72 |   |   |   |
| 3500 | 9 | 28 | 46 | 64 |   |   |   |
| 4000 | 7 | 24 | 39 | 55 |   |   |   |
| 4500 | 6 | 20 | 34 | 48 |   |   |   |
| HV-XT2000 and HV-1500RT load (W) | XT2000 | XT2000 + 1 | XT2000 + 2 | 1500RT | 1500RT + 1 | 1500RT + 2 |   |
| 200 | 95 | 210 | 325 | 51 | 128 | 205 |   |
| 600 | 38 | 86 | 134 | 14 | 42 | 70 |   |
| 900 | 25 | 57 | 90 | 8 | 26 | 45 |   |
| 1000 | 22 | 51 | 81 | 7 | 23 | 40 |   |
| 1200 | 18 | 42 | 67 | 5 | 18 | 32 |   |
| 1300 | 16 | 39 | 62 | 5 | 16 | 29 |   |
| 1600 | 12 | 31 | 50 |   |   |   |   |
| 1800 | 10 | 27 | 44 |   |   |   |   |
| TR-1: three HV-5000RT, each two-cord device on two of them |   |   |   |   |   |   |   |
| Device | Input (W) | Feed 1 | Feed 2 | UPS-A now | UPS-B now | UPS-C now | Source |
| TR1-SW1 | 758.383 | A | B | 379.192 | 379.192 | 0 | W2 |
| TR1-SW2 | 738.468 | B | C | 0 | 369.234 | 369.234 | W2 |
| TR1-SW3 | 508.006 | C | A | 254.003 | 0 | 254.003 | W2 |
| TR1-SW4 | 508.876 | C | A | 254.438 | 0 | 254.438 | W2 |
| TR1-SW5 | 504.301 | C | A | 252.15 | 0 | 252.15 | W2 |
| CORE-A | 210 | A | B | 105 | 105 | 0 | Extract 4 |
| CORE-B | 210 | B | C | 0 | 105 | 105 | Extract 4 |
| HOST-1 | 520 | A | B | 260 | 260 | 0 | Extract 9 |
| HOST-2 | 520 | B | C | 0 | 260 | 260 | Extract 9 |
| REC-1 | 610 | A | B | 305 | 305 | 0 | Extract 10 |
| REC-2 | 610 | B | C | 0 | 305 | 305 | Extract 10 |
| REC-3 | 610 | B | C | 0 | 305 | 305 | Extract 10 |
| REC-F (failover) | 610 | C | A | 305 | 0 | 305 | Extract 10, full-chassis figure |
| Head end TR1-PF1, 4 poles | 295.529 | A | A | 295.529 | 0 | 0 | Extract 6, 85% efficient, one cord |
| Cluster witness (HX-MINI) | 20 | B | B | 0 | 20 | 0 | Allowance, one cord |
| Total load | 7233.56 |   |   | 2410.31 | 2413.43 | 2409.83 |   |
| Load with any one UPS failed (worst case, limit 4,500 W) |   |   |   | 3475.9 | 3757.66 | 3754.06 |   |
| Battery packs on each UPS |   |   |   | 1 | 1 | 1 |   |
| Minutes on battery, next higher load row |   |   |   | 41 | 41 | 41 |   |
| 30 minutes (N-07) |   |   |   | OK |   |   |   |
| 60 minutes (N-13) |   |   |   | NOT MET |   |   |   |
| Minutes with a second pack on each |   |   |   | 67 |   |   |   |
| Cost of the second packs, tax and freight in |   |   |   | 4696.65 |   |   |   |
| Input current, one UPS failed (limit 24 A, 80% of 30 A) |   |   |   | 19.4255 | OK |   |   |
| TR-1 has four L6-30R receptacles. Three are used and the fourth stays free for growth. |   |   |   |   |   |   |   |
| TR-2: two HV-5000RT, each switch on both |   |   |   |   |   |   |   |
| Device | Input (W) |   |   |   |   |   |   |
| TR2-SW1 | 940.791 |   |   |   |   |   |   |
| TR2-SW2 | 939.119 |   |   |   |   |   |   |
| TR2-SW3 | 602.582 |   |   |   |   |   |   |
| Head end TR2-PF1, 4 poles (one cord) | 295.529 |   |   |   |   |   |   |
| Total, all on one UPS if the other fails (limit 4,500 W) | 2778.02 |   |   |   |   |   |   |
| Busier UPS now: half the switches and the head end | 1536.78 |   |   |   |   |   |   |
| Battery packs on each UPS | 1 |   |   |   |   |   |   |
| Minutes on battery, next higher load row | 52 |   |   |   |   |   |   |
| 30 minutes (N-07) | OK |   |   |   |   |   |   |
| Without a pack the table gives 19 minutes at its lowest row, so one pack each is needed. |   |   |   |   |   |   |   |
| Dock enclosures: load, circuit and heat, two boxes against one |   |   |   |   |   |   |   |

… (32 more rows in the original file)

**Sheet: W4 Video storage**

| W4 Video: retention, storage, recorders, and the HQ copy |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Castellan sizing guide CVS-72-SZ rev. C. Door hours from T187\_door\_open\_hours.csv. Capacities are decimal TB. |   |   |   |   |   |   |   |
| How long door recordings are kept (N-02) |   |   |   |   |   |   |   |
| Longest nine-month span in a calendar year (days) | 276 | CTFL 100-K Item 300(b): nine months after delivery |   |   |   |   |   |
| Days from door picture to delivery, and to lock a late claim | 24 | Two weeks in transit (Claims: a week or more on interline moves) and ten days to receive and lock a claim filed on the last day |   |   |   |   |   |
| Retention setting, door cameras (days) | 300 |   |   |   |   |   |   |
| Retention setting, all other cameras (days) | 30 | N-04 |   |   |   |   |   |
| Door-open hours, working doors at Terminal 187 |   |   |   |   |   |   |   |
| Open hours, rows In service | 322136 |   |   |   |   |   |   |
| Door-days, rows In service | 34524 |   |   |   |   |   |   |
| Hours per working door per day, 12 months | 9.3308 | 17 out-of-service rows left out: the register says a working door |   |   |   |   |   |
| Same, busiest ten months in a row | 9.5575 | From the month table below. Storage is checked against this |   |   |   |   |   |
| Factor for footage before and after the door event | 1.08 | Sizing guide section 1 |   |   |   |   |   |
| Planning numbers |   |   |   |   |   |   |   |
| GB per day for 1 Mbps recorded all day | 10.8 |   |   |   |   |   |   |
| Fill limit | 0.9 | Below 10% free the software deletes the oldest footage |   |   |   |   |   |
| Drive size (TB) | 20 | CV-HDD20, the lower cost per TB |   |   |   |   |   |
| Write limit per recorder (Mbps) | 400 |   |   |   |   |   |   |
| Camera limit per recorder | 120 |   |   |   |   |   |   |
| Camera type | Cameras | Planning Mbps each | All at once (Mbps) | TB per day | Days kept | TB held | TB held, busiest ten months |
| Door camera | 148 | 4.2 | 621.6 | 2.8188 | 300 | 845.643 | 866.189 |
| Dock overview camera (4-sensor) | 12 | 14 | 168 | 1.8144 | 30 | 54.432 | 54.432 |
| Interior camera | 12 | 2.5 | 30 | 0.324 | 30 | 9.72 | 9.72 |
| Yard PTZ camera | 8 | 6 | 48 | 0.5184 | 30 | 15.552 | 15.552 |
| Yard fixed camera | 8 | 4.2 | 33.6 | 0.3629 | 30 | 10.8864 | 10.8864 |
| Plate reader camera | 2 | 6 | 12 | 0.1296 | 30 | 3.888 | 3.888 |
| Total | 190 |   | 913.2 | 5.9681 |   | 940.122 | 960.667 |
| Write load is sized with every camera recording at once, as the guide requires. |   |   |   |   |   |   |   |
| Recorders |   |   |   |   |   |   |   |
| Recorders for write load | 3 | Two would be over the limit at any retention |   |   |   |   |   |
| Drives in each recorder | 23 |   |   |   |   |   |   |
| RAID 6 group 1 (at most 12) | 12 |   |   |   |   |   |   |
| RAID 6 group 2 | 10 |   |   |   |   |   |   |
| Hot spare | 1 |   |   |   |   |   |   |
| Data drives (two parity per group) | 18 |   |   |   |   |   |   |
| Usable per recorder at the fill limit (TB) | 324 |   |   |   |   |   |   |
| Recorder | Cameras | Door cameras | All at once (Mbps) | TB held | TB held, busiest ten months | Free for evidence locks (TB) | Result |
| REC-1 | 63 | 50 | 294.4 | 313.036 | 319.977 | 4.023 | OK |
| REC-2 | 63 | 49 | 310.4 | 313.867 | 320.669 | 3.3308 | OK |
| REC-3 | 64 | 49 | 308.4 | 313.219 | 320.021 | 3.9788 | OK |
| Total | 190 | 148 | 913.2 | 940.122 | 960.667 | 11.3327 |   |
| One trailer load locked is about 6 GB (2.7 hours a door cycle at 4.2 Mbps), so 1 TB free holds about 180 locked loads. |   |   |   |   |   |   |   |
| Failover recorder, in its own chassis (N-03) |   |   |   |   |   |   |   |
| Seven days of the busiest recorder (TB) | 14.4405 |   |   |   |   |   |   |
| Drives: four in RAID 6 and a hot spare | 5 |   |   |   |   |   |   |
| Usable at the fill limit (TB) | 36 |   |   |   |   |   |   |
| Room and write rate | OK |   |   |   |   |   |   |
| The copy at HQ (N-15): does the line carry it? |   |   |   |   |   |   |   |
| Door recordings per day (TB) | 2.8188 | Same at 90 days or 300. Retention changes what is kept, not what is sent |   |   |   |   |   |
| Rate to send it in 24 hours, with 10% overhead (Mbps) | 287.101 | Sizing guide section 9 |   |   |   |   |   |
| Circuit (Mbps) | 200 | Register section 3: one carries traffic, one stands by |   |   |   |   |   |
| In use through the day (Mbps) | 70 | Debra Armstrong, 6 August |   |   |   |   |   |
| In use at night (Mbps) | 110 | Debra Armstrong, 6 August |   |   |   |   |   |
| Free at the best hour (Mbps) | 130 |   |   |   |   |   |   |
| Share of a day's recording the line could carry, at best | 0.4528 | Taking the daytime figure for all 24 hours |   |   |   |   |   |
| Line can carry it | NO |   |   |   |   |   |   |
| HQ data drives for the full copy | 47 |   |   |   |   |   |   |
| HQ recorders (19 data drives each, full chassis) | 3 |   |   |   |   |   |   |
| HQ drives with parity and hot spares | 62 |   |   |   |   |   |   |
| HQ recorders and drives, tax and freight in | 77362.4 | HQ has no free recorder capacity (register section 3) |   |   |   |   |   |

… (26 more rows in the original file)

**Sheet: W5 Servers**

| W5 Servers and Windows licences |   |   |   |   |   |
|---|---|---|---|---|---|
| T214\_Local\_Workloads.xlsx, build rules 1 to 8. |   |   |   |   |   |
| Local VMs |   |   |   |   |   |
| VM and role | OS | vCPU | RAM (GB) | Disk at 5 yr (GB) |   |
| T214-DC01, Domain controller, DNS, DHCP | Windows | 4 | 16 | 120 |   |
| T214-FS01, File and scan store | Windows | 4 | 16 | 1800 |   |
| T214-PRN01, Print and label queues | Windows | 4 | 16 | 150 |   |
| T214-DPA01, DockPilot application A | Windows | 12 | 48 | 300 |   |
| T214-DPA02, DockPilot application B | Windows | 12 | 48 | 300 |   |
| T214-DPM01, DockPilot message broker | Windows | 8 | 32 | 250 |   |
| T214-DPR01, DockPilot reporting cache | Windows | 6 | 32 | 900 |   |
| T214-DIM01, Dimensioner server | Windows | 6 | 24 | 1200 |   |
| T214-DIM02, Label and image matcher | Windows | 6 | 24 | 700 |   |
| T214-VMS01, Castellan management server | Windows | 6 | 24 | 350 |   |
| T214-VGW01, Castellan client gateway | Windows | 6 | 16 | 120 |   |
| T214-ACS01, Door access control | Windows | 4 | 16 | 200 |   |
| T214-MON01, Monitoring and patch relay | Windows | 4 | 12 | 400 |   |
| T214-JMP01, Admin jump host | Windows | 2 | 8 | 100 |   |
| T214-DB01, DockPilot database (PostgreSQL) | Linux | 4 | 40 | 900 |   |
| T214-LOG01, Log collector | Linux | 2 | 12 | 600 |   |
| Total |   | 90 | 384 | 8390 |   |
| One HX-740 host, sized to run all of them (N-06) |   |   |   |   |   |
| Test | Needed | Fitted | Result |   | Build |
| Processors per host |   | 2 |   |   | Both sockets filled, so all 16 memory slots work |
| Cores per processor |   | 16 |   |   | HX-CPU16. More cores would only add Windows packs |
| Memory modules per host |   | 16 |   |   | HX-DIMM32, every channel filled with the same part |
| NVMe drives per host |   | 4 |   |   | HX-NVME38, 3.84 TB |
| Cores at 3 vCPU per core | 30 | 32 | OK |   | Rule 3 |
| RAM with 32 GB for the host (GB) | 416 | 512 | OK |   | Rule 3 |
| NVMe raw at 70% fill (GB) | 11985.7 | 15360 | OK |   | Rule 4. Storage is mirrored, each host holds a full copy |
| Hosts in the cluster |   | 2 |   |   | Rules 1 and 2 |
| Windows Server licences |   |   |   |   |   |
| Windows VMs |   | 14 |   |   | The other two run Linux |
| 16-core packs to cover one host |   | 2 |   |   |   |
| Datacenter packs, both hosts |   | 4 | 24620 |   | VMs move at any time, so each host is licensed for all of them |
| Standard packs for the same rights |   | 28 | 29932 |   | Costs more. Standard also lacks Storage Spaces Direct, which rule 1 requires |
| Cluster witness |   |   |   |   |   |
| Sites in service use a share at HQ as witness (rule 5). With both WAN circuits down that share is gone, and one more host failure would stop the cluster. |   |   |   |   |   |
| An HX-MINI in TR-1 holds the witness share, so N-06 holds with both circuits down and one host failed. |   |   |   |   |   |

**Sheet: W6 Links and licences**

| W6 Optics, cords, stack cables and licences |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Counts that feed the component schedule. |   |   |   |   |   |   |   |   |   |   |
| Fiber and 10G links. Figures are totals for the link type |   |   |   |   |   |   |   |   |   |   |
| Link type | Links | SR, 0-70 C | LR, 0-70 C | LR-I | SR-I | LX 1G | DAC 3 m | Cord OM4 | Cord OS2 | Location of optics |
| TR-1 stack to CORE-A and CORE-B | 2 | 4 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | TR-1 |
| Recorders to CORE-A and CORE-B (4 x 2) | 8 | 16 | 0 | 0 | 0 | 0 | 0 | 8 | 0 | TR-1 |
| Hosts to CORE-A and CORE-B (2 x 2) | 4 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | TR-1 |
| TR-2 uplinks, TR-1 end | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 2 | TR-1 |
| TR-2 uplinks, TR-2 end | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 2 | TR-2 |
| TE-4 and TE-3 uplinks, TR-1 end | 4 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 4 | TR-1 |
| TE-4 and TE-3 cross-connect in TR-2 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | TR-2 |
| TE-4 uplinks, enclosure end | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 2 | TE-4 |
| TE-3 uplinks, enclosure end | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 2 | TE-3 |
| TE-4 switch to switch | 2 | 0 | 0 | 0 | 4 | 0 | 0 | 2 | 0 | TE-4 |
| TE-3 switch to switch | 2 | 0 | 0 | 0 | 4 | 0 | 0 | 2 | 0 | TE-3 |
| Guard booth uplinks, TR-1 end | 2 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 2 | TR-1 |
| Guard booth uplinks, booth end | 2 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 2 | Guard booth |
| Yard poles P1 to P4, TR-1 end | 4 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 4 | TR-1 |
| Yard poles P5 to P8, TR-2 end | 4 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 4 | TR-2 |
| Total by location |   | SR | LR | LR-I | SR-I | LX 1G | DAC 3 m | Cord OM4 | Cord OS2 |   |
| TR-1 |   | 20 | 6 | 0 | 0 | 6 | 4 | 10 | 12 |   |
| TR-2 |   | 0 | 2 | 0 | 0 | 4 | 0 | 0 | 10 |   |
| TE-4 |   | 0 | 0 | 2 | 4 | 0 | 0 | 2 | 2 |   |
| TE-3 |   | 0 | 0 | 2 | 4 | 0 | 0 | 2 | 2 |   |
| Guard booth |   | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 2 |   |
| Spares, two of each type (N-14) |   | 2 | 2 | 2 | 2 | 2 |   |   |   |   |
| Free at the depot (SR and OM4 cords) |   | 22 |   |   |   |   |   | 60 |   |   |
| Depot stock covers it |   | OK |   |   |   |   |   | OK |   |   |
| Enclosure switches form a chain: first to CORE-A, last to CORE-B. Any one uplink or chain link can fail and every switch still has a path. |   |   |   |   |   |   |   |   |   |   |
| SR optics only work on multimode cords inside a room. The backbone is single-mode OS2, so links between rooms take LR or LX. |   |   |   |   |   |   |   |   |   |   |
| Cat 6A cords |   |   |   |   |   |   |   |   |   |   |
| Cord | Count | What |   |   |   |   |   |   |   |   |
| TR-1: panel to switch, 5 ft | 181 | One per scheduled device |   |   |   |   |   |   |   |   |
| TR-2: panel to switch, 5 ft | 106 | One per scheduled device |   |   |   |   |   |   |   |   |
| TE-4: panel to switch, 5 ft | 50 | One per scheduled device |   |   |   |   |   |   |   |   |
| TE-3: panel to switch, 5 ft | 52 | One per scheduled device |   |   |   |   |   |   |   |   |
| Guard booth: panel to switch, 5 ft | 5 | One per scheduled device |   |   |   |   |   |   |   |   |
| TR-1: UPS cards, witness, 10 ft | 4 | W2 |   |   |   |   |   |   |   |   |
| TR-2: UPS cards, witness, 10 ft | 2 | W2 |   |   |   |   |   |   |   |   |
| TE-4: UPS cards, witness, 10 ft | 1 | W2 |   |   |   |   |   |   |   |   |
| TE-3: UPS cards, witness, 10 ft | 1 | W2 |   |   |   |   |   |   |   |   |
| Guard booth: UPS cards, witness, 10 ft | 1 | W2 |   |   |   |   |   |   |   |   |
| Dock: outlet to device, 5 ft | 208 | Wall, joist and spine devices |   |   |   |   |   |   |   |   |
| Dock: outlet to device, 10 ft | 32 | Stands and dimensioners |   |   |   |   |   |   |   |   |
| Office: outlet to device, 5 ft | 26 | Cameras, access points, door controllers |   |   |   |   |   |   |   |   |
| Office: outlet to device, 10 ft | 123 | Desks, printers, conference units, kiosks |   |   |   |   |   |   |   |   |
| Guard booth: outlet to device, 10 ft | 5 |   |   |   |   |   |   |   |   |   |
| Yard: pole unit to camera, 10 ft | 16 | Two cameras a pole |   |   |   |   |   |   |   |   |
| Every copper device has a cord at both ends | OK |   |   |   |   |   |   |   |   |   |
| Licences that follow a count |   |   |   |   |   |   |   |   |   |   |
| Licence | Count | Rule |   |   |   |   |   |   |   |   |
| CVMS-CAM and CVMS-CARE5 | 190 | One per IP address. A four-sensor camera has one. The failover recorder needs none |   |   |   |   |   |   |   |   |
| NL-LIC-AP-5 | 35 | One per access point in service |   |   |   |   |   |   |   |   |
| Switch licences | 17 | One per switch, two cores included. Four C48 licences come with the depot switches |   |   |   |   |   |   |   |   |

**Sheet: Assumptions**

| Assumptions, exclusions and items considered and not bought |   |   |
|---|---|---|
| Read this way |   |   |
| 1 | N-08, power supply | Read as the supply units inside switches, recorders and hosts. TR-1 and TR-2 also ride through a failed UPS. At each dock enclosure both supplies hang on one UPS, because ASI-07 gives one receptacle on one circuit. A second UPS there needs option 7C (\$2,900) and about \$3,760 of equipment for each … |
| 2 | Door-open signal, N-01 | Storage is sized on recording while the door is open. No door contact for the 148 dock doors appears on the device schedule, the drawings or the catalog. Roy Mitchell is asked to confirm the source by 28 August. Recording around the clock instead would hold about 2,010 TB of door footage against … |
| 3 | Yard cameras, N-08 | The powered-fiber data sheet lists one power input on the head end and no second supply. Treated as a single point of failure for four poles. A spare NL-PF-HE8 is \$2,039.63 with tax and freight. It is not on the register's spares list and there is no room for it in the AFE. |
| 4 | Patch cords | T-001 gives patch cords to the Owner with no exception, so a cord is listed at both ends of every building drop, devices furnished by others included. Two uses have no outdoor or heat rating in the catalog: the cords at the poles and in the enclosures. |
| 5 | Port load | Schedule draw times the IEEE 802.3 cable factor for the class. This is above the true load on short drops. Set-aside is the class value. |
| 6 | Two-cord devices | Taken to share load equally between their two supplies. |
| 7 | Witness | 20 W allowed for the HX-MINI. The failover recorder is taken at the full 610 W although it holds five drives. |
| 8 | TR-1 PDUs | Three UPS feed three Division 27 PDUs placed between the two load racks, so 2 m cords reach. The fourth L6-30R stays unused. |
| 9 | Copper handoff from routers and firewalls | Network Operations brings its own cords and optics. TR-1 has free access ports and each core has free SFP+ ports. |
| 10 | Spare access points | A spare takes over the licence of the unit it replaces. Spare switches get their own licence because the ports stay disabled without it. |
| 11 | Evidence locks | Claims locks footage as claims arrive. Free space for locks is on W4. If locks grow past it, each recorder has one empty drive bay. |
| To confirm with suppliers before 31 August |   |   |
| 12 | HV-XT2000 | The extract does not give outlet count, depth or the rating of the HV-NMC card in heat. Each box needs six outlets, and the box is 24 in. deep. |
| 13 | NL-PF-HE8 and NL-PF-RU90 | Whether the head end has any internal redundancy, and the operating temperature of both units. The extract is silent. |
| 14 | Depot switches | Four NL-C48U-E are unreserved. Tyler Crabtree holds them once the schedule is signed. If they go elsewhere, new ones take 14 weeks, to 7 December. |
| Considered and not bought |   |   |
| 15 | NL-C48U-E, new | 14 weeks. Would arrive 7 December. |
| 16 | NL-A48X | 8 weeks. Would arrive 26 October, after the depot date. |
| 17 | NL-IE16P | End of sale. Not allowed in a new design. |
| 18 | NL-C48-3750, 11 at depot | End of support 31 January 2027, eleven weeks after opening. Not a catalog item. |
| 19 | HV-1500RT, 2 at depot | Used, batteries dated June 2021. The booth gets a new one. |
| 20 | NL-AP655I, 38 at depot | Not a catalog item, and an indoor prior model. |
| 21 | NL-C24P-E, HX-DIMM32, NL-SFP-10G-LR at depot | All reserved for others. |
| 22 | NL-POLE-SW4 | Takes 100 to 240 V. The pole circuit is 277 V and dead in daylight. |
| 23 | EC-4000 | Does not fit the circuits with one box, and is not needed with two. See W3. |
| 24 | HV-PDU-30 | Division 27 furnishes PDUs. |
| 25 | CV-D4 at 8 fps | Register asks for 15 fps. The sizing guide says 8 fps is not for claims. |
| 26 | WS25-STD-16 | Costs more for 14 VMs that move between hosts, and lacks Storage Spaces Direct. |

… (3 more sheets in the original file: By catalog no, Catalog, T187 hours)

## T214\_Memo\_to\_Diana\_Yazzie.docx

[Open the file](output/T214_Memo_to_Diana_Yazzie.docx) · Word document, 41 KB

**Memo**

**To** Diana Yazzie, Director, Infrastructure Engineering

**From** \[name\], Infrastructure Engineering

**Copy** Bernice Guerrero, Debra Armstrong, Dwight Sanders, Arjun Nguyen, Roy Mitchell, Fatima McDonald, Tyler Crabtree

**Date** 19 August 2026

**Subject** Terminal 214: component schedule for signature, AFE 26-0417

**Please sign the attached component schedule by Friday, 21 August.** It comes to **\$604,048** with tax, freight and one construction change, against the AFE limit of \$605,000. That leaves \$952 and no contingency. Everything is at the Dallas depot by 12 October, a week early.

It meets every Must, with one exception at the yard poles. Three lesser needs are left out: 60 minutes of battery at TR-1, the video copy at HQ, and the dock screens. Your signature also does two things that cannot wait: it claims four depot switches we cannot buy new in time, and it releases the request Roy must have by 28 August.

#### What we are buying

| **Group**                                      | **What it gives**                                                            | **Amount**       |
|------------------------------------------------|------------------------------------------------------------------------------|------------------|
| Cameras, recorders, video software             | 190 cameras, three recorders and a failover recorder, 300 days of door video | \$240,680.00     |
| Switches, core, switch licences, optics, cords | Switching for 410 devices, with 20% spare ports                              | \$104,488.70     |
| Wireless                                       | 35 access points, every one on a full-power port                             | \$50,430.00      |
| Yard pole power and fiber                      | Power and data from indoors to eight poles                                   | \$26,055.00      |
| UPS and batteries                              | At least 41 minutes everywhere                                               | \$38,930.00      |
| Servers and Windows licences                   | Two hosts, either able to run the terminal alone                             | \$56,520.00      |
| On-site spares                                 | The full list in N-14                                                        | \$22,260.00      |
| **Equipment at contract price**                |                                                                              | **\$539,363.70** |
| Sales tax 8.25% and freight 2.0%               |                                                                              | \$55,284.78      |
| Construction                                   | One added dock enclosure, as quoted                                          | \$9,400.00       |
| **Total against \$605,000**                    |                                                                              | **\$604,048.48** |

#### Answers to the 6 August thread

**Bernice: door video is kept 300 days.** The tariff gives customers nine months after delivery, which is up to 276 days. I added 24 for transit and for claims that arrive on the last day.

**Dwight: 90 days is not enough.** It would save \$18,704. At Terminal 187, 41% of claim dollars came in after day 90. On the \$3.1 million paid on Dallas freight last year, that share is about \$1.27 million argued without pictures.

**Debra: the copy at HQ does not work at 90 days or at 300.** Retention changes what we keep, not what we send. Each day’s door video needs 287 Mbps around the clock. The line has 130 Mbps free at best, so it would carry under half. HQ also needs about \$77,000 of recorders. Until that is solved, a fire in TR-1 would destroy the door video. The fix is a larger circuit and HQ storage under their own AFE.

**Dwight: the east dock needs two boxes, and neither goes over your cage.** One box at line 17 does reach every device, but it cannot run them. It would draw 2,261 W through an 1,800 W UPS, overload its circuit, and reach 159 F inside on a design day. The switches and UPS are rated to 140 F. One box at line 20, as drawn, leaves 30 drops too long to use, 24 of them door cameras. Two boxes, at lines 14 and 20, run at 135 F with every drop in reach.

**Dwight: the screens are not in this order.** They cost \$14,862 and the money is gone. They also have no network drops, and the catalog gives no heat rating for a dock that reaches 112 F. If Operations funds them, ask Roy for the drops before 28 August.

#### What gives, and why

| **Need and owner**                                                                        | **What you get instead**                                                                                                           | **Why this one**                                                                                                                                                                                               |
|-------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **N-13**, 60 minutes of battery at TR-1. Arjun Nguyen. Should                             | 41 minutes. The UPS can signal the servers to shut down in order inside that time. Arjun to set the trigger; I suggest 15 minutes. | Three more packs cost \$4,697 and put us \$3,745 over. They plug in later, with no construction. Cutting spares or spare ports instead would leave us waiting weeks for parts, or TR-1 almost full on day one. |
| **N-15**, door video copy at HQ. Debra Armstrong. Should                                  | One copy on site, with a failover recorder.                                                                                        | The line cannot carry it. Money alone in this AFE would not fix that.                                                                                                                                          |
| **N-16**, eight dock screens. Dwight Sanders. Could                                       | Nothing at opening.                                                                                                                | Lowest rank on the register, and \$13,910 over the limit if added.                                                                                                                                             |
| **N-08**, no outage from one failed supply, at the yard poles only. Debra Armstrong. Must | A failed head end stops four poles, eight cameras, until it is replaced.                                                           | No catalog unit lists a second supply. A spare head end is \$2,040 and should be the first use of any money that comes back. I need Debra to accept this in writing by 28 August.                              |

One more limit on N-08: each dock enclosure has one UPS feeding both supplies in its switches. A failed supply or uplink stops nothing there, but a failed UPS would. TR-1 and TR-2 ride through that too.

#### What I need from construction

Roy, items 1 to 3 are our written request under ASI-07 once Diana signs.

|     | **Request**                                                                                                                                                                                                                                                            | **By**                                 |
|-----|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------|
| 1   | **Option 7B, one added enclosure, tag TE-4, at column line 14 (X = 650).** Same as TE-3, centered on the spine tray at 10 ft AFF, with its own 120 V, 20 A circuit, 5-20R receptacle, 12-strand OS2 from TR-2 and 4 rack units of patch panel. \$9,400 to AFE 26-0417. | Request 28 August. Installed 9 October |
| 2   | **Leave TE-3 at line 20.** We are not using options 7A or 7C.                                                                                                                                                                                                          | 28 August                              |
| 3   | **Re-home the 107 drops shown to TR-3:** 50 to TE-4, 52 to TE-3, 5 to TR-2. The Device assignment sheet lists each one.                                                                                                                                                | 28 August                              |
| 4   | **Tell us where the door-open signal comes from.** Video records only while a door is open. I found no contact for the 148 dock doors on the schedule or drawings. Without one, storage would not hold 300 days.                                                       | 28 August                              |
| 5   | **Patch two fiber pairs from each enclosure through TR-2 to TR-1,** and install our hybrid cable to the eight poles (5,700 ft, cut to length). Do not use the pole lighting circuit: it is 277 V and off by day.                                                       | Cable at depot 12 October              |

#### Other choices that matter

- **Four full-power switches come from depot stock.** They carry the access points and save \$39,160 before tax. New ones take 14 weeks and would arrive on 7 December.

- **Yard cameras get power and data from indoors, on powered fiber.** The pole lights are fed at 277 V and only after dark, so the pole-top kit would fail N-04.

- **The server cluster’s tie-breaker sits at the terminal, not at HQ.** Other sites keep it at HQ. With both circuits down, one more failed host would stop the dock.

- **Windows Datacenter costs less than Standard here,** \$24,620 against \$29,932, because any server may move to either host.

Purchase orders go out on 31 August in one batch. Contract prices hold to 30 September. With \$952 left, anything added must replace something.

Approved as scheduled: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Diana Yazzie Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_
