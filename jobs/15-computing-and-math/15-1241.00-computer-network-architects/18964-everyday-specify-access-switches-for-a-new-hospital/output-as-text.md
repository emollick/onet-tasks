# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Berryessa\_Access\_Switch\_Requirements.xlsx

[Open the file](output/Berryessa_Access_Switch_Requirements.xlsx) · Excel workbook, 61 KB

**Sheet: Summary**

| Berryessa access switches: requirement and choice by room |   |   |   |   |
|---|---|---|---|---|
| Based on drop schedule Rev C, NET-04 v3.2 and Norvane ordering guide OG-4300-11. Ports and PoE include 20% growth. |   |   |   |   |
| Requirement | TR-1W | TR-1E | TR-2 | TR-A |
| Devices on opening day | 105 | 88 | 73 | 16 |
| Multigig ports required | 16 | 27 | 10 | 5 |
| 1 Gb/s ports required | 111 | 80 | 78 | 15 |
| PoE required (W) | 1537.2 | 1459.68 | 1010.4 | 395.52 |
| Uplinks required (one to each core) | 2 x 10 Gb/s | 2 x 25 Gb/s | 2 x 10 Gb/s | 2 x 10 Gb/s |
| What we buy | TR-1W | TR-1E | TR-2 | TR-A |
| Switches | 2 x NV4300-48M<br>1 x NV4300-48P | 1 x NV4300-24M<br>1 x NV4300-48M<br>1 x NV4300-48P | 2 x NV4300-48M | 1 x NV4300-24M |
| Ports provided<br>(multigig + 1 Gb/s) | 24 + 120 | 36 + 84 | 24 + 72 | 24 + 0 |
| Power supplies (two per switch) | 6 x 1100 W | 6 x 1100 W | 4 x 1100 W | 2 x 715 W |
| PoE provided, one feed down (W) | 2370 | 2375 | 1570 | 430 |
| Uplink modules | 2 x NV-UM-4X | 2 x NV-UM-2Y | 2 x NV-UM-4X | 1 x NV-UM-4X |
| Uplink connection, both ends | 2 x 10G direct-attach cable, 3 m | 4 x SFP-25G-LR<br>on single-mode F-02 | 4 x SFP-10G-SR<br>on multimode F-03 | 4 x SFP-10G-LR<br>on single-mode F-04 |
| Stacking cables, 0.5 m | 3 | 3 | 2 | None |
| Licenses, five years | 3 x Base | 3 x Base | 2 x Base | 1 x Plus |
| On-site spares: one 1100 W supply, one 715 W supply, and one each of SFP-25G-LR, SFP-10G-SR and SFP-10G-LR. |   |   |   |   |
| What drove the less obvious choices |   |   |   |   |
| TR-1E needs 25 Gb/s uplinks because of imaging. Eight stations opening CTs together would take 14.6 seconds on one 10 Gb/s uplink, against a target of 10. |   |   |   |   |
| TR-1E uses single-mode fiber. The run is 118 m and the 25 Gb/s multimode optic stops at 100 m. |   |   |   |   |
| TR-2 gets two multigig switches. One would have enough ports, but it would carry every access point on the floor. |   |   |   |   |
| TR-A needs the Plus license. Its fiber leaves the building, so it must be encrypted with MACsec. |   |   |   |   |
| All three stacks need 1100 W supplies. The 715 W size falls short on PoE, and the 1600 W size will not run on the 120 V in TR-1E. |   |   |   |   |
| Assumptions |   |   |   |   |
| The MACsec license on the core pair covers 256-bit encryption on the two ports facing the annex. The ordering guide for the core was not in the package. |   |   |   |   |
| The rooms with 10 Gb/s uplinks get the 10 Gb/s module (NV-UM-4X). The 25 Gb/s module would also work at 10, but neither the standard nor the traffic calls for it. |   |   |   |   |
| Phase 2 in TR-2 (8 desk phones with PCs and 2 access points) is not counted, as the standard says. It does fit within the 20% growth: it uses all the multigig growth and nearly all the PoE growth. |   |   |   |   |

**Sheet: Requirements**

| Requirements by room, with the working |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = input from a source document, black = calculated. NET-04 is our Access Switching Standard v3.2. |   |   |   |   |   |   |   |   |   |   |   |
| Rules used |   |   |   |   |   |   |   |   |   |   |   |
| Growth added to ports, PoE and bandwidth |   | 0.2 | NET-04 sections 2, 3 and 5 |   |   |   |   |   |   |   |   |
| Highest oversubscription on one surviving uplink (x:1) |   | 20 | NET-04 section 5 |   |   |   |   |   |   |   |   |
| Multigig port if a device needs more than (Gb/s) |   | 1 | NET-04 section 2 |   |   |   |   |   |   |   |   |
| Multigig port if a device needs more than (W) |   | 30 | NET-04 section 2 |   |   |   |   |   |   |   |   |
| 802.3 class |   | 1 | 2 | 3 | 4 | 5 | 6 |   |   |   |   |
| Watts the switch reserves for that class (NET-04 section 3) |   | 4 | 7 | 15.4 | 30 | 45 | 60 |   |   |   |   |
| 1. Devices connected on opening day |   |   |   |   |   |   |   |   |   |   |   |
| Code | Device | Port speed (Gb/s) | 802.3 class | Watts reserved | Port type | TR-1W | TR-1E | TR-2 | TR-A | Site | Note |
| AP-I | Wi-Fi 6E access point, indoor | 5 | 5 | 45 | Multigig | 11 | 13 | 8 | 2 | 34 | Datasheet says 37.5 W. The switch reserves 45 W for Class 5. |
| AP-O | Wi-Fi 6E access point, outdoor, heated | 2.5 | 6 | 60 | Multigig | 1 | 1 | 0 | 1 | 3 |   |
| PTZ | Parking / yard PTZ camera | 1 | 6 | 60 | Multigig | 1 | 0 | 0 | 1 | 2 | 1 Gb/s is enough, but 60 W is above PoE+, so it needs a multigig port. |
| CAM | Fixed dome camera | 1 | 3 | 15.4 | 1 Gb/s | 13 | 10 | 5 | 4 | 32 |   |
| DC | Door controller, 2-door | 1 | 4 | 30 | 1 Gb/s | 4 | 5 | 3 | 1 | 13 | Exactly 30 W, so a 1 Gb/s PoE+ port is enough. |
| INT | Video intercom door station | 1 | 3 | 15.4 | 1 Gb/s | 2 | 0 | 0 | 0 | 2 |   |
| TEL | Patient telemetry antenna | 1 | 3 | 15.4 | 1 Gb/s | 0 | 6 | 0 | 0 | 6 |   |
| WP | Desk phone with PC on pass-through | 1 | 2 | 7 | 1 Gb/s | 38 | 23 | 43 | 4 | 108 | Phone and PC share one jack, so one port. |
| PH | Phone, no PC | 1 | 2 | 7 | 1 Gb/s | 7 | 2 | 2 | 0 | 11 |   |
| WS | Workstation, no phone | 1 | None | 0 | 1 Gb/s | 14 | 6 | 4 | 0 | 24 |   |
| RAD | Diagnostic reading station | 2.5 | None | 0 | Multigig | 0 | 8 | 0 | 0 | 8 | Speed from the Imaging speeds sheet. |
| CT | CT console | 1 | None | 0 | 1 Gb/s | 0 | 1 | 0 | 0 | 1 | Speed from the Imaging speeds sheet. |
| MR | MRI host | 1 | None | 0 | 1 Gb/s | 0 | 1 | 0 | 0 | 1 | Speed from the Imaging speeds sheet. |
| DR | Digital radiography PC | 1 | None | 0 | 1 Gb/s | 0 | 2 | 0 | 0 | 2 | Speed from the Imaging speeds sheet. |
| US | Ultrasound cart, docked | 1 | None | 0 | 1 Gb/s | 0 | 2 | 0 | 0 | 2 | Speed from the Imaging speeds sheet. |
| CARM | Surgical C-arm, docked | 1 | None | 0 | 1 Gb/s | 0 | 1 | 0 | 0 | 1 | Speed from the Imaging speeds sheet. |
| LAB | Benchtop analyzer | 0.1 | None | 0 | 1 Gb/s | 0 | 3 | 0 | 0 | 3 |   |
| LBL | Label printer | 0.1 | None | 0 | 1 Gb/s | 4 | 2 | 0 | 1 | 7 |   |
| PTR | Multifunction printer | 1 | None | 0 | 1 Gb/s | 7 | 2 | 4 | 1 | 14 |   |
| SGN | Digital signage player | 1 | None | 0 | 1 Gb/s | 2 | 0 | 3 | 0 | 5 |   |
| BAS | Building automation controller | 0.1 | None | 0 | 1 Gb/s | 1 | 0 | 1 | 1 | 3 |   |
| Devices connected on opening day |   |   |   |   |   | 105 | 88 | 73 | 16 | 282 |   |
| Spare jacks (not counted) |   |   |   |   |   | 12 | 11 | 13 | 2 | 38 | Growth covers spare, future and analog jacks (NET-04 section 2). |
| Future Phase 2 jacks (not counted) |   |   |   |   |   | 0 | 0 | 10 | 0 | 10 |   |
| Analog jacks (not counted) |   |   |   |   |   | 3 | 0 | 1 | 0 | 4 |   |
| Jacks pulled |   |   |   |   |   | 120 | 99 | 97 | 18 | 334 | Three more rows are marked "Deleted Rev C" and are left out. |
| Jacks pulled, per Guadalupe's cover sheet |   |   |   |   |   | 120 | 99 | 97 | 18 | 334 | Matches. |
| 2. Ports by type |   |   |   |   |   |   |   |   |   |   |   |
| Step |   |   |   |   |   | TR-1W | TR-1E | TR-2 | TR-A | Site | How it is worked out |
| Multigig devices |   |   |   |   |   | 13 | 22 | 8 | 4 | 47 | Access points, PTZ cameras and reading stations. |
| MULTIGIG PORTS REQUIRED |   |   |   |   |   | 16 | 27 | 10 | 5 | 58 | Plus 20%, rounded up. |
| 1 Gb/s devices |   |   |   |   |   | 92 | 66 | 65 | 12 | 235 | Everything else. |
| 1 Gb/s PORTS REQUIRED |   |   |   |   |   | 111 | 80 | 78 | 15 | 284 | Plus 20%, rounded up. May sit on spare multigig ports. |
| Total ports required |   |   |   |   |   | 127 | 107 | 88 | 20 | 342 |   |
| 3. PoE load (watts) |   |   |   |   |   |   |   |   |   |   |   |
| Step |   |   |   |   |   | TR-1W | TR-1E | TR-2 | TR-A | Site | How it is worked out |
| Class 2 devices |   |   |   |   |   | 315 | 175 | 315 | 28 | 833 | Phones: number of devices x 7 W. |
| Class 3 devices |   |   |   |   |   | 231 | 246.4 | 77 | 61.6 | 616 | Dome cameras, intercoms, telemetry: number of devices x 15.4 W. |
| Class 4 devices |   |   |   |   |   | 120 | 150 | 90 | 30 | 390 | Door controllers: number of devices x 30 W. |
| Class 5 devices |   |   |   |   |   | 495 | 585 | 360 | 90 | 1530 | Indoor access points: number of devices x 45 W. |
| Class 6 devices |   |   |   |   |   | 120 | 60 | 0 | 120 | 300 | Outdoor access points, PTZ cameras: number of devices x 60 W. |
| PoE on opening day |   |   |   |   |   | 1281 | 1216.4 | 842 | 329.6 | 3669 |   |
| PoE REQUIRED |   |   |   |   |   | 1537.2 | 1459.68 | 1010.4 | 395.52 | 4402.8 | Plus 20%. |
| 4. Uplink speed (Gb/s) |   |   |   |   |   |   |   |   |   |   |   |
| Step |   |   |   |   |   | TR-1W | TR-1E | TR-2 | TR-A | Site | How it is worked out |
| Port speed of all 5 Gb/s devices |   |   |   |   |   | 55 | 65 | 40 | 10 |   | Indoor access points. |
| Port speed of all 2.5 Gb/s devices |   |   |   |   |   | 2.5 | 22.5 | 0 | 2.5 |   | Outdoor access points and reading stations. |
| Port speed of all 1 Gb/s devices |   |   |   |   |   | 88 | 61 | 64 | 11 |   | At their full port speed, whatever they really use. |
| Port speed of all 100 Mb/s devices |   |   |   |   |   | 0.5 | 0.5 | 0.1 | 0.2 |   | Lab analyzers, label printers, building automation. |

… (6 more rows in the original file)

**Sheet: Hardware by room**

| Hardware and software by room |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Quantities include the core switch end of every uplink. Parts from Norvane ordering guide OG-4300-11, January 2026. |   |   |   |   |   |   |   |
| Room | Item | Part number | In the room | At the core | Total | How many, and where | Why this one |
| TR-1W |   |   |   |   |   |   |   |
| TR-1W | Switch | NV4300-48M | 2 | 0 | 2 | 12 multigig ports each | The room needs 127 ports, so three switches at least. 16 multigig ports need two of this model. It also lets the 12 access points split 6 and 6. |
| TR-1W | Switch | NV4300-48P | 1 | 0 | 1 | 1 to bring the stack to 144 ports | A third 48M would also fit, but adds 12 multigig ports the room does not need. |
| TR-1W | Power supply | NV-PWR-1100AC | 6 | 0 | 6 | 2 per switch, one on feed A and one on feed B | 715 W supplies give 1,277 W of PoE across the stack and 1,537 W is required. The 1600 W supply is larger than needed. |
| TR-1W | Uplink module | NV-UM-4X | 2 | 0 | 2 | 1 in each of two switches | Matches the 10 Gb/s uplinks. Two modules so the uplinks leave from different switches. NV-UM-2Y would also run at 10 Gb/s, but nothing here needs 25. |
| TR-1W | Stacking cable | NV-STK-50CM | 3 | 0 | 3 | 1 per switch, cabled as a ring |   |
| TR-1W | Direct-attach cable | DAC-10G-3M | 2 | 0 | 2 | 1 per uplink. One cable serves both ends | The core is in the next rack, 2.4 m port to port. NET-04 calls for copper, and the 1 m cable is too short. |
| TR-1W | License | LIC-NV43-48-BASE-5Y | 3 | 0 | 3 | 1 per switch | Base covers everything NET-04 section 6 requires. No fiber leaves the building, so Plus is not needed. |
| TR-1E |   |   |   |   |   |   |   |
| TR-1E | Switch | NV4300-24M | 1 | 0 | 1 | 24 multigig ports | The room needs 107 ports, so three switches at least. This mix has the fewest ports that fit (120), with 36 multigig against 27 needed. |
| TR-1E | Switch | NV4300-48M | 1 | 0 | 1 | 12 multigig ports | Second multigig switch, so the 14 access points split 7 and 7. |
| TR-1E | Switch | NV4300-48P | 1 | 0 | 1 | 48 ports at 1 Gb/s | Two 48P with the 24M would leave only 24 multigig ports, 3 short. |
| TR-1E | Power supply | NV-PWR-1100AC | 6 | 0 | 6 | 2 per switch, one on feed A and one on feed B | 715 W supplies give 1,287 W of PoE across the stack and 1,460 W is required. This room has 120 V feeds, and the 1600 W supply needs 200 V or more. |
| TR-1E | Uplink module | NV-UM-2Y | 2 | 0 | 2 | 1 in each of two switches | The only module with 25 Gb/s ports. |
| TR-1E | Stacking cable | NV-STK-50CM | 3 | 0 | 3 | 1 per switch, cabled as a ring |   |
| TR-1E | Optic | SFP-25G-LR | 2 | 2 | 4 | 2 uplinks x 2 ends, on single-mode fiber F-02 | The run is 118 m. The multimode 25 Gb/s optic reaches 100 m on our OM4, so the uplinks move to the single-mode cable. |
| TR-1E | License | LIC-NV43-24-BASE-5Y | 1 | 0 | 1 | 1 for the 24-port switch | Base covers everything NET-04 section 6 requires. No fiber leaves the building, so Plus is not needed. |
| TR-1E | License | LIC-NV43-48-BASE-5Y | 2 | 0 | 2 | 1 for each 48-port switch |   |
| TR-2 |   |   |   |   |   |   |   |
| TR-2 | Switch | NV4300-48M | 2 | 0 | 2 | 12 multigig ports each | One 48M and one 48P would have enough ports, but all 8 access points would hang off one switch. Two 48M split them 4 and 4. |
| TR-2 | Power supply | NV-PWR-1100AC | 4 | 0 | 4 | 2 per switch, one on feed A and one on feed B | 715 W supplies give 840 W of PoE across the stack and 1,010 W is required. |
| TR-2 | Uplink module | NV-UM-4X | 2 | 0 | 2 | 1 in each of two switches | Matches the 10 Gb/s uplinks. Two modules so the uplinks leave from different switches. NV-UM-2Y would also run at 10 Gb/s, but nothing here needs 25. |
| TR-2 | Stacking cable | NV-STK-50CM | 2 | 0 | 2 | 1 per switch, cabled as a ring |   |
| TR-2 | Optic | SFP-10G-SR | 2 | 2 | 4 | 2 uplinks x 2 ends, on multimode fiber F-03 | 64 m, well inside the 400 m reach on OM4. |
| TR-2 | License | LIC-NV43-48-BASE-5Y | 2 | 0 | 2 | 1 per switch | Base covers everything NET-04 section 6 requires. No fiber leaves the building, so Plus is not needed. |
| TR-A |   |   |   |   |   |   |   |
| TR-A | Switch | NV4300-24M | 1 | 0 | 1 | 1 switch, no stack | 20 ports needed, 5 of them multigig. The 24P has no multigig ports. The 48M would also fit, with twice the ports. |
| TR-A | Power supply | NV-PWR-715AC | 2 | 0 | 2 | 2 per switch, one on feed A and one on feed B | One supply gives 430 W of PoE and 396 W is required. It runs on the 120 V in this room. |
| TR-A | Uplink module | NV-UM-4X | 1 | 0 | 1 | 1 module, two ports used | A single switch takes both uplinks on its one module. The module supports MACsec. |
| TR-A | Optic | SFP-10G-LR | 2 | 2 | 4 | 2 uplinks x 2 ends, on single-mode fiber F-04 | Single-mode is the only fiber to the annex. 210 m. |
| TR-A | License | LIC-NV43-24-PLUS-5Y | 1 | 0 | 1 | 1 per switch | The fiber runs underground to another building, so NET-04 requires MACsec 256-bit. Only Plus includes it. The core end is covered by its own license. |
| Spares held on site |   |   |   |   |   |   |   |
| Spares | Power supply | NV-PWR-1100AC | 1 | 0 | 1 | 1 of each size in use | NET-04 section 7. Stacking cables and direct-attach cables are not spared, and spare switches are held at Cambrian. |
| Spares | Power supply | NV-PWR-715AC | 1 | 0 | 1 | 1 of each size in use |   |
| Spares | Optic | SFP-25G-LR | 1 | 0 | 1 | 1 of each type in use |   |
| Spares | Optic | SFP-10G-SR | 1 | 0 | 1 | 1 of each type in use |   |
| Spares | Optic | SFP-10G-LR | 1 | 0 | 1 | 1 of each type in use |   |
| Core ports used: four SFP28 ports on each NV6500, one for each room. Every room has one uplink to each core switch. |   |   |   |   |   |   |   |

**Sheet: Quote request**

| Request for quote: Norvane access switches, Berryessa hospital |   |   |   |   |
|---|---|---|---|---|
| To |   | Jin Greene, Bayline Network Supply |   |   |
| From |   | Leticia Baker, Purchasing, Arroyo Crest Veterinary Specialists |   |   |
| Deliver to |   | Arroyo Crest Veterinary Specialists, Berryessa Hospital, San Jose, CA |   |   |
| Timing |   | The hospital opens in August 2026 and we need the equipment well before then. |   |   |
| Line | Part number | Description | Quantity | Remarks |
| 1 | NV4300-48M | Access switch, 36 x 1 Gb/s PoE+ and 12 x multigig 802.3bt ports | 5 |   |
| 2 | NV4300-48P | Access switch, 48 x 1 Gb/s PoE+ ports | 2 |   |
| 3 | NV4300-24M | Access switch, 24 x multigig 802.3bt ports | 2 |   |
| 4 | NV-PWR-1100AC | Power supply, 1100 W AC | 17 | Two for each of 8 switches, plus 1 spare |
| 5 | NV-PWR-715AC | Power supply, 715 W AC | 3 | Two for one NV4300-24M, plus 1 spare |
| 6 | NV-UM-4X | Uplink module, 4 x SFP+ (1/10 Gb/s) | 5 |   |
| 7 | NV-UM-2Y | Uplink module, 2 x SFP28 (10/25 Gb/s) | 2 |   |
| 8 | NV-STK-50CM | Stacking cable, 0.5 m | 8 | Two stacks of 3 switches and one stack of 2 |
| 9 | DAC-10G-3M | Direct-attach twinax cable, 10 Gb/s, SFP+ both ends, 3 m | 2 |   |
| 10 | SFP-25G-LR | Optic, 25 Gb/s, single-mode, duplex LC | 5 | Single optics, not pairs. Includes 1 spare |
| 11 | SFP-10G-SR | Optic, 10 Gb/s, multimode, duplex LC | 5 | Single optics, not pairs. Includes 1 spare |
| 12 | SFP-10G-LR | Optic, 10 Gb/s, single-mode, duplex LC | 5 | Single optics, not pairs. Includes 1 spare |
| 13 | LIC-NV43-48-BASE-5Y | Software license, Base tier, 48-port switch, 5 years | 7 | For the NV4300-48M and NV4300-48P switches |
| 14 | LIC-NV43-24-BASE-5Y | Software license, Base tier, 24-port switch, 5 years | 1 | For one NV4300-24M |
| 15 | LIC-NV43-24-PLUS-5Y | Software license, Plus tier, 24-port switch, 5 years | 1 | For the other NV4300-24M. Needed for MACsec 256-bit |
| Notes for the quote |   |   |   |   |
| 1. Quantities are the full order. Spares are already included. |   |   |   |   |
| 2. Part numbers are from the Norvane NV4300 ordering guide OG-4300-11, January 2026. Please quote these exact parts and tell us before substituting anything. |   |   |   |   |
| 3. Each power supply should come with its C13 to C14 AC cord, so no cords are listed. |   |   |   |   |
| 4. Please give the lead time for each line, and say when the five-year license term starts. |   |   |   |   |
| 5. Some optics and cables plug into two Norvane NV6500 core switches (SFP28 ports). Those are already on order and are not part of this request. |   |   |   |   |

**Sheet: Imaging speeds**

| Imaging: port speeds and the 7:30 rounds |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Targets from Aisha Miller, 03/12/2026. MB = 1,000,000 bytes. Blue = input, black = calculated. |   |   |   |   |   |   |   |
| Share of line rate DICOM really achieves | 0.7 |   |   |   |   |   |   |
| 1. Port speed for each imaging device |   |   |   |   |   |   |   |
| Device | Transfer | Study size (MB) | Target (s) | Speed needed (Mb/s) | Line rate needed at 70% (Mb/s) | Port speed chosen (Gb/s) | Time at that port speed (s) |
| CT console (CT) | Send to PACS | 1600 | 60 | 213.333 | 304.762 | 1 | 18.2857 |
| MRI host (MR) | Send to PACS | 650 | 60 | 86.6667 | 123.809 | 1 | 7.4286 |
| Digital radiography (DR) | Send to PACS | 120 | 10 | 96 | 137.143 | 1 | 1.3714 |
| Ultrasound / echo (US) | Send to PACS | 480 | 30 | 128 | 182.857 | 1 | 5.4857 |
| C-arm (CARM) | Send to PACS | 900 | 60 | 120 | 171.429 | 1 | 10.2857 |
| Reading station (RAD), CT study | Open from PACS | 1600 | 10 | 1280 | 1828.57 | 2.5 | 7.3143 |
| Reading station (RAD), MRI study | Open from PACS | 650 | 10 | 520 | 742.857 | 1 | 7.4286 |
| Every modality needs more than 100 Mb/s but fits in 1 Gb/s. The reading stations are set by the CT study: 1 Gb/s would take 18 seconds, so they need 2.5 Gb/s and a multigig port. |   |   |   |   |   |   |   |
| 2. Eight reading stations open a CT together (all in TR-1E) |   |   |   |   |   |   |   |
| Reading stations | 8 | From the drop schedule: six in the reading room, two in surgery planning |   |   |   |   |   |
| Speed needed by all of them (Gb/s) | 10.24 | Stations x speed needed for a CT in 10 seconds |   |   |   |   |   |
| Line rate needed at 70% (Gb/s) | 14.6286 | This is what one surviving uplink must carry |   |   |   |   |   |
| Time over one 10 Gb/s uplink (s) | 14.6286 | Misses the 10 second target, so 10 Gb/s is not enough |   |   |   |   |   |
| Time over one 25 Gb/s uplink (s) | 7.3143 | Meets it. The limit is now each station's own 2.5 Gb/s port |   |   |   |   |   |

**Sheet: Switch choice**

| Switch choice: what was compared |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rule (NET-04 section 4): fewest switches, then fewest total ports, then fewest multigig ports. No switch may serve more than half the access points. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Models (Norvane ordering guide) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Model | 1 Gb/s ports | Multigig ports | Switch power (W) | PoE, 2 x 715 W redundant | PoE, 2 x 1100 W redundant | PoE, 2 x 1600 W redundant |   |   |   |   |   |   |   |
| NV4300-24P | 24 | 0 | 140 | 445 | 720 | 720 |   |   |   |   |   |   |   |
| NV4300-48P | 48 | 0 | 165 | 437 | 800 | 1260 |   |   |   |   |   |   |   |
| NV4300-24M | 0 | 24 | 180 | 430 | 790 | 1250 |   |   |   |   |   |   |   |
| NV4300-48M | 36 | 12 | 190 | 420 | 785 | 1240 |   |   |   |   |   |   |   |
| NV4300-48T is left out: it has no PoE, and NET-04 section 2 wants PoE on every access port. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Combinations compared |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Room | 24P | 48P | 24M | 48M | Switches | 1 Gb/s ports | Multigig ports | Total ports | Multigig needed | Total needed | Enough ports? | AP split possible? | Result |
| TR-1W | 0 | 1 | 0 | 2 | 3 | 120 | 24 | 144 | 16 | 127 | Yes | Yes | CHOSEN. Fewest multigig ports of the two that fit. |
| TR-1W | 0 | 0 | 0 | 3 | 3 | 108 | 36 | 144 | 16 | 127 | Yes | Yes | Fits, but 12 more multigig ports than the choice above. |
| TR-1W | 0 | 0 | 1 | 2 | 3 | 72 | 48 | 120 | 16 | 127 | No | Yes | 7 ports short. |
| TR-1W | 0 | 2 | 0 | 1 | 3 | 132 | 12 | 144 | 16 | 127 | No | No | 4 multigig ports short. |
| TR-1E | 0 | 1 | 1 | 1 | 3 | 84 | 36 | 120 | 27 | 107 | Yes | Yes | CHOSEN. Fewest total ports, then fewest multigig ports. |
| TR-1E | 0 | 0 | 1 | 2 | 3 | 72 | 48 | 120 | 27 | 107 | Yes | Yes | Same total, but 12 more multigig ports. |
| TR-1E | 0 | 0 | 0 | 3 | 3 | 108 | 36 | 144 | 27 | 107 | Yes | Yes | Fits, but 24 more ports. |
| TR-1E | 0 | 2 | 1 | 0 | 3 | 96 | 24 | 120 | 27 | 107 | No | No | 3 multigig ports short, and one switch has all the APs. |
| TR-1E | 0 | 1 | 0 | 2 | 3 | 120 | 24 | 144 | 27 | 107 | No | Yes | 3 multigig ports short. |
| TR-2 | 0 | 0 | 0 | 2 | 2 | 72 | 24 | 96 | 10 | 88 | Yes | Yes | CHOSEN. Smallest pair that can split the access points. |
| TR-2 | 0 | 1 | 0 | 1 | 2 | 84 | 12 | 96 | 10 | 88 | Yes | No | Enough ports, but all 8 access points on one switch. |
| TR-2 | 0 | 0 | 1 | 1 | 2 | 36 | 36 | 72 | 10 | 88 | No | Yes | 16 ports short. |
| TR-A | 0 | 0 | 1 | 0 | 1 | 0 | 24 | 24 | 5 | 20 | Yes | One switch | CHOSEN. Smallest single switch that fits. |
| TR-A | 0 | 0 | 0 | 1 | 1 | 36 | 12 | 48 | 5 | 20 | Yes | One switch | Fits, but 24 more ports. |
| TR-A | 1 | 0 | 0 | 0 | 1 | 24 | 0 | 24 | 5 | 20 | No | One switch | No multigig ports. |
| One switch fewer is never enough: two switches reach 96 ports at most (TR-1W needs 127, TR-1E 107), and one reaches 48 (TR-2 needs 88). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. Power supply size (one size per stack, smallest that works) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Room | PoE required (W) | Stack PoE with 715 W | Stack PoE with 1100 W | Room voltage | Choice |   |   |   |   |   |   |   |   |
| TR-1W | 1537.2 | 1277 | 2370 | 208 | 1100 W |   |   |   |   |   |   |   |   |
| TR-1E | 1459.68 | 1287 | 2375 | 120 | 1100 W |   |   |   |   |   |   |   |   |
| TR-2 | 1010.4 | 840 | 1570 | 208 | 1100 W |   |   |   |   |   |   |   |   |
| TR-A | 395.52 | 430 | 790 | 120 | 715 W |   |   |   |   |   |   |   |   |
| PoE is not shared between stack members, so each switch is also checked on its own on the Device split sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4. Will it fit the room? Rack space, UPS and circuits (sheet T-601) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Room | Switch power (W) | PoE required (W) | Draw at 92% efficiency (W) | Core switches (W) | Total on one feed (W) | UPS rating (W) | Share of UPS | Amps on one feed | 80% of breaker (A) | Rack units used | Rack units free | Fits? |   |
| TR-1W | 545 | 1537.2 | 2263.26 | 900 | 3163.26 | 4500 | 0.7029 | 15.208 | 24 | 3 | 8 | Yes |   |
| TR-1E | 535 | 1459.68 | 2168.13 | 0 | 2168.13 | 2700 | 0.803 | 18.0678 | 24 | 3 | 10 | Yes |   |
| TR-2 | 380 | 1010.4 | 1511.3 | 0 | 1511.3 | 2700 | 0.5597 | 7.2659 | 24 | 2 | 12 | Yes |   |
| TR-A | 180 | 395.52 | 625.565 | 0 | 625.565 | 1350 | 0.4634 | 5.213 | 16 | 1 | 3 | Yes |   |
| This assumes one feed carries everything, at full growth and full class wattage. T-601 lists no other load on these UPSs apart from the core pair. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Device split**

| A device split that meets the rules |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| One way to place the opening-day devices. It shows that every switch, on its own, has the ports and PoE it needs after 20% growth. |   |   |   |   |   |   |   |   |   |   |   |
| Room |   | TR-1W | TR-1W | TR-1W | TR-1E | TR-1E | TR-1E | TR-2 | TR-2 | TR-A | Agrees with count? |
| Stack member |   | 1 | 2 | 3 | 1 | 2 | 3 | 1 | 2 | 1 |   |
| Model |   | NV4300-48M | NV4300-48M | NV4300-48P | NV4300-24M | NV4300-48M | NV4300-48P | NV4300-48M | NV4300-48M | NV4300-24M |   |
| Uplinks |   | 1 x 10G | 1 x 10G | - | 1 x 25G | 1 x 25G | - | 1 x 10G | 1 x 10G | 2 x 10G |   |
| AP-I | Wi-Fi 6E access point, indoor | 6 | 5 | 0 | 7 | 6 | 0 | 4 | 4 | 2 | Yes |
| AP-O | Wi-Fi 6E access point, outdoor, heated | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | Yes |
| PTZ | Parking / yard PTZ camera | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | Yes |
| CAM | Fixed dome camera | 4 | 4 | 5 | 0 | 4 | 6 | 3 | 2 | 4 | Yes |
| DC | Door controller, 2-door | 1 | 1 | 2 | 0 | 2 | 3 | 1 | 2 | 1 | Yes |
| INT | Video intercom door station | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Yes |
| TEL | Patient telemetry antenna | 0 | 0 | 0 | 0 | 3 | 3 | 0 | 0 | 0 | Yes |
| WP | Desk phone with PC on pass-through | 12 | 12 | 14 | 0 | 10 | 13 | 22 | 21 | 4 | Yes |
| PH | Phone, no PC | 2 | 2 | 3 | 0 | 1 | 1 | 1 | 1 | 0 | Yes |
| WS | Workstation, no phone | 4 | 4 | 6 | 0 | 2 | 4 | 2 | 2 | 0 | Yes |
| RAD | Diagnostic reading station | 0 | 0 | 0 | 5 | 3 | 0 | 0 | 0 | 0 | Yes |
| CT | CT console | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | Yes |
| MR | MRI host | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | Yes |
| DR | Digital radiography PC | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | Yes |
| US | Ultrasound cart, docked | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | Yes |
| CARM | Surgical C-arm, docked | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | Yes |
| LAB | Benchtop analyzer | 0 | 0 | 0 | 0 | 1 | 2 | 0 | 0 | 0 | Yes |
| LBL | Label printer | 1 | 1 | 2 | 0 | 1 | 1 | 0 | 0 | 1 | Yes |
| PTR | Multifunction printer | 2 | 2 | 3 | 0 | 1 | 1 | 2 | 2 | 1 | Yes |
| SGN | Digital signage player | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 2 | 0 | Yes |
| BAS | Building automation controller | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 1 | Yes |
| Multigig devices |   | 7 | 6 | 0 | 12 | 10 | 0 | 4 | 4 | 4 |   |
| Multigig devices with 20% growth |   | 8.4 | 7.2 | 0 | 14.4 | 12 | 0 | 4.8 | 4.8 | 4.8 |   |
| Multigig ports on the switch |   | 12 | 12 | 0 | 24 | 12 | 0 | 12 | 12 | 24 |   |
| All devices |   | 35 | 34 | 36 | 12 | 38 | 38 | 37 | 36 | 16 |   |
| All devices with 20% growth |   | 42 | 40.8 | 43.2 | 14.4 | 45.6 | 45.6 | 44.4 | 43.2 | 19.2 |   |
| All ports on the switch |   | 48 | 48 | 48 | 24 | 48 | 48 | 48 | 48 | 24 |   |
| Access points |   | 6 | 6 | 0 | 7 | 7 | 0 | 4 | 4 | 3 |   |
| Share of the room's access points |   | 0.5 | 0.5 | 0 | 0.5 | 0.5 | 0 | 0.5 | 0.5 | 1 |   |
| PoE on opening day (W) |   | 535 | 490 | 256 | 315 | 574.8 | 326.6 | 417.2 | 424.8 | 329.6 |   |
| PoE with 20% growth (W) |   | 642 | 588 | 307.2 | 378 | 689.76 | 391.92 | 500.64 | 509.76 | 395.52 |   |
| PoE budget on one supply (W) |   | 785 | 785 | 800 | 790 | 785 | 800 | 785 | 785 | 430 |   |
| Within the limits? |   | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |   |
| TR-A has one switch, so the half-of-access-points rule does not apply. In TR-2, some 1 Gb/s devices will use spare multigig ports as the room fills. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Parts by room**

| Parts by room |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Cross-check: the lines on Hardware by room, added up by part, against the quantities on Quote request. |   |   |   |   |   |   |   |   |
| Part number | TR-1W | TR-1E | TR-2 | TR-A | Spares | Total | Quote request | Agrees? |
| NV4300-48M | 2 | 1 | 2 | 0 | 0 | 5 | 5 | Yes |
| NV4300-48P | 1 | 1 | 0 | 0 | 0 | 2 | 2 | Yes |
| NV4300-24M | 0 | 1 | 0 | 1 | 0 | 2 | 2 | Yes |
| NV-PWR-1100AC | 6 | 6 | 4 | 0 | 1 | 17 | 17 | Yes |
| NV-PWR-715AC | 0 | 0 | 0 | 2 | 1 | 3 | 3 | Yes |
| NV-UM-4X | 2 | 0 | 2 | 1 | 0 | 5 | 5 | Yes |
| NV-UM-2Y | 0 | 2 | 0 | 0 | 0 | 2 | 2 | Yes |
| NV-STK-50CM | 3 | 3 | 2 | 0 | 0 | 8 | 8 | Yes |
| DAC-10G-3M | 2 | 0 | 0 | 0 | 0 | 2 | 2 | Yes |
| SFP-25G-LR | 0 | 4 | 0 | 0 | 1 | 5 | 5 | Yes |
| SFP-10G-SR | 0 | 0 | 4 | 0 | 1 | 5 | 5 | Yes |
| SFP-10G-LR | 0 | 0 | 0 | 4 | 1 | 5 | 5 | Yes |
| LIC-NV43-48-BASE-5Y | 3 | 2 | 2 | 0 | 0 | 7 | 7 | Yes |
| LIC-NV43-24-BASE-5Y | 0 | 1 | 0 | 0 | 0 | 1 | 1 | Yes |
| LIC-NV43-24-PLUS-5Y | 0 | 0 | 0 | 1 | 0 | 1 | 1 | Yes |

**Sheet: Drops Rev C**

| Drop schedule, Rev C |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Copied unchanged from GSC-25-1187 Rev C (03/11/2026). The Requirements sheet counts devices from these rows. |   |   |   |   |   |   |   |   |   |   |
| Item | Jack ID | Telecom room | Room no. | Room name | Device code | Outlet location | Cable | Est. length (ft) | Status | Remarks |
| 1 | 1W-A01 | TR-1W | 1.01 | Main lobby / reception | AP-I | Ceiling | Cat 6A | 137 | Active |   |
| 2 | 1W-A02 | TR-1W | 1.01 | Main lobby / reception | PTR | 18" AFF | Cat 6 | 153 | Active |   |
| 3 | 1W-A03 | TR-1W | 1.01 | Main lobby / reception | WP | 18" AFF | Cat 6 | 131 | Active |   |
| 4 | 1W-A04 | TR-1W | 1.01 | Main lobby / reception | WP | 18" AFF | Cat 6 | 132 | Active |   |
| 5 | 1W-A05 | TR-1W | 1.01 | Main lobby / reception | WP | 18" AFF | Cat 6 | 162 | Active |   |
| 6 | 1W-A06 | TR-1W | 1.01 | Main lobby / reception | WP | 18" AFF | Cat 6 | 134 | Active |   |
| 7 | 1W-A07 | TR-1W | 1.01 | Main lobby / reception | SGN | Wall 72" | Cat 6 | 151 | Active |   |
| 8 | 1W-A08 | TR-1W | 1.01 | Main lobby / reception | SGN | Wall 72" | Cat 6 | 131 | Active |   |
| 9 | 1W-A09 | TR-1W | 1.01 | Main lobby / reception | CAM | Ceiling | Cat 6 | 160 | Active |   |
| 10 | 1W-A10 | TR-1W | 1.01 | Main lobby / reception | CAM | Ceiling | Cat 6 | 141 | Active |   |
| 11 | 1W-A11 | TR-1W | 1.01 | Main lobby / reception | INT | Wall 48" | Cat 6 | 130 | Active | Door station |
| 12 | 1W-A12 | TR-1W | 1.01 | Main lobby / reception | DC | Above door, secure side | Cat 6 | 133 | Active |   |
| 13 | 1W-A13 | TR-1W | 1.01 | Main lobby / reception | - | 18" AFF | Cat 6 | 155 | Spare |   |
| 14 | 1W-A14 | TR-1W | 1.01 | Main lobby / reception | - | 18" AFF | Cat 6 | 154 | Spare |   |
| 15 | 1W-A15 | TR-1W | 1.02 | Cat waiting | AP-I | Ceiling | Cat 6A | 78 | Active |   |
| 16 | 1W-A16 | TR-1W | 1.02 | Cat waiting | WP | 18" AFF | Cat 6 | 68 | Active |   |
| 17 | 1W-A17 | TR-1W | 1.02 | Cat waiting | CAM | Ceiling | Cat 6 | 98 | Active |   |
| 18 | 1W-A18 | TR-1W | 1.03 | Discharge &amp; billing | WP | 18" AFF | Cat 6 | 157 | Active |   |
| 19 | 1W-A19 | TR-1W | 1.03 | Discharge &amp; billing | WP | 18" AFF | Cat 6 | 190 | Active |   |
| 20 | 1W-A20 | TR-1W | 1.03 | Discharge &amp; billing | WP | 18" AFF | Cat 6 | 161 | Active |   |
| 21 | 1W-A21 | TR-1W | 1.03 | Discharge &amp; billing | PTR | 18" AFF | Cat 6 | 168 | Active |   |
| 22 | 1W-A22 | TR-1W | 1.03 | Discharge &amp; billing | - | 18" AFF | Cat 6 | 157 | Spare |   |
| 23 | 1W-A23 | TR-1W | 1.04 | Exam 1 | WP | 18" AFF | Cat 6 | 218 | Active |   |
| 24 | 1W-A24 | TR-1W | 1.04 | Exam 1 | WS | 18" AFF | Cat 6 | 196 | Active |   |
| 25 | 1W-A25 | TR-1W | 1.05 | Exam 2 | WP | 18" AFF | Cat 6 | 104 | Active |   |
| 26 | 1W-A26 | TR-1W | 1.05 | Exam 2 | WS | 18" AFF | Cat 6 | 137 | Active |   |
| 27 | 1W-A27 | TR-1W | 1.06 | Exam 3 | WP | 18" AFF | Cat 6 | 98 | Active |   |
| 28 | 1W-A28 | TR-1W | 1.06 | Exam 3 | WS | 18" AFF | Cat 6 | 106 | Active |   |
| 29 | 1W-A29 | TR-1W | 1.07 | Exam 4 | WP | 18" AFF | Cat 6 | 116 | Active |   |
| 30 | 1W-A30 | TR-1W | 1.07 | Exam 4 | WS | 18" AFF | Cat 6 | 89 | Active |   |
| 31 | 1W-A31 | TR-1W | 1.08 | Exam 5 | WP | 18" AFF | Cat 6 | 211 | Active |   |
| 32 | 1W-A32 | TR-1W | 1.08 | Exam 5 | WS | 18" AFF | Cat 6 | 227 | Active |   |
| 33 | 1W-A33 | TR-1W | 1.09 | Exam 6 | WP | 18" AFF | Cat 6 | 231 | Active |   |
| 34 | 1W-A34 | TR-1W | 1.09 | Exam 6 | WS | 18" AFF | Cat 6 | 226 | Active |   |
| 35 | 1W-A35 | TR-1W | 1.10 | Exam 7 | WP | 18" AFF | Cat 6 | 230 | Active |   |
| 36 | 1W-A36 | TR-1W | 1.10 | Exam 7 | WS | 18" AFF | Cat 6 | 206 | Active |   |
| 37 | 1W-A37 | TR-1W | 1.11 | Exam 8 | WP | 18" AFF | Cat 6 | 147 | Active |   |
| 38 | 1W-A38 | TR-1W | 1.11 | Exam 8 | WS | 18" AFF | Cat 6 | 176 | Active |   |
| 39 | 1W-A39 | TR-1W | 1.12 | TR-1W / main equipment room | CAM | Ceiling | Cat 6 | 47 | Active |   |
| 40 | 1W-A40 | TR-1W | 1.12 | TR-1W / main equipment room | BAS | In BAS panel | Cat 6 | 14 | Active | Controller by mechanical contractor |
| 41 | 1W-A41 | TR-1W | 1.12 | TR-1W / main equipment room | ANLG | Wall 48" | Cat 6 | 24 | Analog | Fire alarm dialer line 1 |
| 42 | 1W-A42 | TR-1W | 1.12 | TR-1W / main equipment room | ANLG | Wall 48" | Cat 6 | 42 | Analog | Fire alarm dialer line 2 |
| 43 | 1W-A43 | TR-1W | 1.13 | Corridor west | AP-I | Ceiling | Cat 6A | 254 | Active |   |
| 44 | 1W-A44 | TR-1W | 1.13 | Corridor west | AP-I | Ceiling | Cat 6A | 247 | Active |   |
| 45 | 1W-A45 | TR-1W | 1.13 | Corridor west | CAM | Ceiling | Cat 6 | 240 | Active |   |
| 46 | 1W-A46 | TR-1W | 1.13 | Corridor west | CAM | Ceiling | Cat 6 | 249 | Active |   |
| 47 | 1W-A47 | TR-1W | 1.13 | Corridor west | PH | Wall 48" | Cat 6 | 249 | Active |   |
| 48 | 1W-A48 | TR-1W | 1.13 | Corridor west | - | 18" AFF | Cat 6 | 243 | Spare |   |
| 49 | 1W-B01 | TR-1W | 1.14 | ER entrance &amp; triage | AP-I | Ceiling | Cat 6A | 137 | Active |   |
| 50 | 1W-B02 | TR-1W | 1.14 | ER entrance &amp; triage | WP | 18" AFF | Cat 6 | 133 | Active |   |
| 51 | 1W-B03 | TR-1W | 1.14 | ER entrance &amp; triage | WP | 18" AFF | Cat 6 | 137 | Active |   |
| 52 | 1W-B04 | TR-1W | 1.14 | ER entrance &amp; triage | WP | 18" AFF | Cat 6 | 127 | Active |   |
| 53 | 1W-B05 | TR-1W | 1.14 | ER entrance &amp; triage | PTR | 18" AFF | Cat 6 | 158 | Active |   |
| 54 | 1W-B06 | TR-1W | 1.14 | ER entrance &amp; triage | LBL | Counter 44" | Cat 6 | 141 | Active |   |
| 55 | 1W-B07 | TR-1W | 1.14 | ER entrance &amp; triage | CAM | Ceiling | Cat 6 | 155 | Active |   |
| 56 | 1W-B08 | TR-1W | 1.14 | ER entrance &amp; triage | DC | Above door, secure side | Cat 6 | 153 | Active |   |
| 57 | 1W-B09 | TR-1W | 1.14 | ER entrance &amp; triage | INT | Wall 48" | Cat 6 | 143 | Active | Door station |

… (280 more rows in the original file)
