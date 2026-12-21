# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## A-102\_Clean\_side\_plan\_RevC.pdf

[Open the file](inputs/A-102_Clean_side_plan_RevC.pdf) · PDF, 5 KB

```
D
E
F
G
H
J
K
1
2
3
4
5
6
STORES
IDF-2
RACK
SW-IDF2
DISPATCH
CLEAN
FINISHING
DOOR 6
DOOR 7
DOOR 8
TAGGING
REPAIR
FOLD LINE 1
FOLD LINE 2
PACK-OUT
SHD-25
RP-21
RP-26
RP-22
RP-23
RP-24
RP-25
FD-6
LP-2C
LP-2D
NOTES
1. A bay takes the letter of the gridline on its
    left and the number of the gridline above it.
2. Read point posts and benches field checked
    2026-06-09, M. Peters.
3. Door 7 and Door 8 portal posts are inside
    the building, 10 in off the south wall.
4. Grid spacing 24 ft by 20 ft.
5. Reader enclosures are on the W post at
    RP-23, RP-24 and RP-25.
LEGEND
Portal post
Read point number
RF shield panel
Lighting and power panel
N
TRINITY BASIN HEALTHCARE LINEN SERVICE
Plant 1, Dallas, TX
Plant Engineering
CLEAN SIDE PLAN
RFID Phase 2 read points
Rev C  2026-06-10  As installed
Drawn MP   Checked GD
Drawing A-102     Not to scale
```

## Commissioning\_log\_26-0417.docx

[Open the file](inputs/Commissioning_log_26-0417.docx) · Word document, 42 KB

Job 26-0417, RFID Phase 2, clean side. Trinity Basin Healthcare Linen Service, Plant 1, Dallas  
Field lead: Floyd Vargas. Customer contacts: Leticia Cruz (RFID), Alice Castro (network), Mark Peters (maintenance)

#### 1. Daily entries

| **Date, 2026** | **Where**           | **Entry**                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
|----------------|---------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Mon 18 May     | RP-21, RP-26, IDF-2 | Set EDGE-02 in IDF-2 rack at U22, switch port 12. Hung bench readers and pads at RP-21 and RP-26. No outlet within reach at the tagging bench, so no injector. Ran Cat6 to the switch and RDR-21 takes its PoE from there. Repair bench came in 4 ft shorter than drawn, with a shelf right where the overhead antenna goes. Agreed with L. Cruz to leave ANT-26-2 out. Port 2 capped. Antenna (s/n C25-41830) handed to M. Peters as a spare, stores shelf C-14. |
| Tue 19 May     | RP-22               | Tunnel frame bolted to fold line 2, four antennas up, reader enclosure on operator side of frame. Photo-eye set 6 in upstream of the antenna plane per design.                                                                                                                                                                                                                                                                                                    |
| Wed 20 May     | RP-23               | Conduit over the pack-out opening blocked at fire door FD-6 track. Went up and around. 25 ft won't make it, so ports 3 and 4 re-pulled in LMR-400, 30 ft each. Design LMR-240 for those two not used.                                                                                                                                                                                                                                                             |
| Thu 21 May     | RP-24               | Antennas, eyes and light up at Door 7. Reader s/n N4-260879 will not boot. Tried switch port 16, then 17, same result. Good PoE at the jack. Dead on arrival, RMA 55218 opened. Left the run on port 17. The two E post cables were landed swapped: upper is on port 3, lower on port 4. Both dressed and clamped already, so left that way. Names in the reader config will follow the wiring.                                                                   |
| Fri 22 May     | RP-25               | Door 8 up. New door operator sits in the header raceway path, so the E side cables go over it. 40 ft each in LMR-400, not 35.                                                                                                                                                                                                                                                                                                                                     |
| Tue 26 May     | All                 | A. Castro assigned VLAN 46 for Phase 2 (10.20.46.0/24). VLAN 40 is to be plant controls and the Phase 1 readers only. Last octets kept as planned. Loaded design settings to RP-21, 22, 23, 25 and 26.                                                                                                                                                                                                                                                            |
| Thu 28 May     | RP-24               | Replacement reader N4-261309 installed at Door 7 and configured. It shipped with firmware 4.2.1. The other three NR-440s are on 4.1.3.                                                                                                                                                                                                                                                                                                                            |
| Tue 2 Jun      | RP-22               | Reads starting late at line speed, first bundle of a run missed on most tries. Moved PE-22-A from 6 in to 20 in upstream and stretched the hold after the eye clears from 1.5 s to 2.5 s. Clean after that. Bottom antenna was picking up bundles on the return belt below, dropped it from 24.0 to 22.5 dBm.                                                                                                                                                     |
| Wed 3 Jun      | RP-24, RP-25        | Door 8 reading carts staged at Door 7, 60 to 90 stray tags a run. Door 8: E upper tilted from 15 to 30 deg down, E side power cut from 31.5 to 27.0 dBm, W side from 31.0 to 30.0. Down to about 5 strays a run. Tags on parked carts also kept answering on S1 at both doors, so both doors changed to S2. Will add a shield panel between the doors.                                                                                                            |
| Fri 5 Jun      | RP-22 to RP-25      | Shield panel SHD-25 installed on the W post of Door 8, facing Door 7. Aluminum sheet 48 x 96 in, 0.063 in thick, UHMW face, bonded to building steel. Strays at Door 8 now zero. RDR-22, 23 and 25 brought up to 4.2.1 to match RDR-24. NR-210s stay on 2.8.0, that is current for them.                                                                                                                                                                          |
| Tue 9 Jun      | All                 | Acceptance run with K. Elliott's dispatch crew and L. Cruz. All read points passed. Settings exported at the end of the day, no changes since. System accepted 2026-06-09.                                                                                                                                                                                                                                                                                        |

#### 2. As-left antennas and cables (checked 9 June)

Height is to antenna center, above finished floor. W and E are the posts as you face north from the doors. Left and right at RP-22 are as you look downstream. Power settings are in the export.

| **RP** | **Port** | **Position**            | **Antenna** | **Serial no.** | **Height, in** | **Tilt, deg** | **Cable** | **Length, ft** |
|--------|----------|-------------------------|-------------|----------------|----------------|---------------|-----------|----------------|
| RP-21  | 1        | Under bench top, center | CA-NF12     | F12-07731      | 33             | facing up     | LMR-240   | 6              |
| RP-22  | 1        | Top                     | CA-9025C    | C25-41806      | 66             | facing down   | LMR-240   | 8              |
| RP-22  | 2        | Left                    | CA-9025C    | C25-41807      | 48             | 0             | LMR-240   | 8              |
| RP-22  | 3        | Right                   | CA-9025C    | C25-41809      | 48             | 0             | LMR-240   | 12             |
| RP-22  | 4        | Bottom                  | CA-9025C    | C25-41810      | 30             | facing up     | LMR-240   | 12             |
| RP-23  | 1        | W lower                 | CA-9025C    | C25-41812      | 30             | 0             | LMR-240   | 15             |
| RP-23  | 2        | W upper                 | CA-9025C    | C25-41813      | 62             | 15 down       | LMR-240   | 15             |
| RP-23  | 3        | E lower                 | CA-9025C    | C25-41815      | 30             | 0             | LMR-400   | 30             |
| RP-23  | 4        | E upper                 | CA-9025C    | C25-41816      | 62             | 15 down       | LMR-400   | 30             |
| RP-24  | 1        | W lower                 | CA-9025C    | C25-41819      | 30             | 0             | LMR-240   | 15             |
| RP-24  | 2        | W upper                 | CA-9025C    | C25-41820      | 66             | 15 down       | LMR-240   | 15             |
| RP-24  | 3        | E upper                 | CA-9025C    | C25-41822      | 66             | 15 down       | LMR-400   | 35             |
| RP-24  | 4        | E lower                 | CA-9025C    | C25-41821      | 30             | 0             | LMR-400   | 35             |
| RP-25  | 1        | W lower                 | CA-9025C    | C25-41824      | 30             | 0             | LMR-240   | 15             |
| RP-25  | 2        | W upper                 | CA-9025C    | C25-41825      | 66             | 15 down       | LMR-240   | 15             |
| RP-25  | 3        | E lower                 | CA-9025C    | C25-41827      | 30             | 0             | LMR-400   | 40             |
| RP-25  | 4        | E upper                 | CA-9025C    | C25-41828      | 66             | 30 down       | LMR-400   | 40             |
| RP-26  | 1        | Under bench top, center | CA-NF12     | F12-07734      | 33             | facing up     | LMR-240   | 6              |

Cable routes: RP-22 along tunnel frame. RP-23 ports 1 and 2 in W post, 3 and 4 in overhead conduit around FD-6. RP-24 and RP-25 ports 1 and 2 in W post, 3 and 4 in header raceway. Benches, clipped to underside.

#### 3. As-left enclosures, triggers and indicators

| **RP** | **Device**             | **Model** | **Serial no.** | **Where**                                                                                        | **Wired to**                       |
|--------|------------------------|-----------|----------------|--------------------------------------------------------------------------------------------------|------------------------------------|
| RP-22  | ENC-22 (RDR-22 inside) | N4X-1412  |                | Tunnel frame, operator side, 50 in AFF                                                           | Panel LP-2C ckt 11                 |
| RP-22  | PE-22-A                | PX-30R    | HX-711820      | 20 in upstream of antenna plane, 4 in above belt                                                 | GPI 1                              |
| RP-22  | SL-22                  | TL-2      | LT-97406       | Tunnel frame, operator side                                                                      | GPO 1 green, GPO 2 red             |
| RP-23  | ENC-23 (RDR-23 inside) | N4X-1412  |                | W post, 54 in AFF                                                                                | Panel LP-2C ckt 13                 |
| RP-23  | PE-23-A                | PX-30R    | HX-711823      | Plant side of posts, 24 in AFF                                                                   | GPI 1                              |
| RP-23  | PE-23-B                | PX-30R    | HX-711824      | Staging side of posts, 24 in AFF                                                                 | GPI 2                              |
| RP-23  | SL-23                  | TL-2H     | LT-98120       | Top of W post                                                                                    | GPO 1 green, GPO 2 red, GPO 3 horn |
| RP-24  | ENC-24 (RDR-24 inside) | N4X-1412  |                | W post, 54 in AFF                                                                                | Panel LP-2D ckt 4                  |
| RP-24  | PE-24-A                | PX-30R    | HX-711826      | Plant side of posts, 24 in AFF                                                                   | GPI 1                              |
| RP-24  | PE-24-B                | PX-30R    | HX-711827      | Door side of posts, 24 in AFF                                                                    | GPI 2                              |
| RP-24  | SL-24                  | TL-2H     | LT-98121       | Top of W post                                                                                    | GPO 1 green, GPO 2 red, GPO 3 horn |
| RP-25  | ENC-25 (RDR-25 inside) | N4X-1412  |                | W post, 54 in AFF                                                                                | Panel LP-2D ckt 6                  |
| RP-25  | PE-25-A                | PX-30R    | HX-711829      | Plant side of posts, 24 in AFF                                                                   | GPI 1                              |
| RP-25  | PE-25-B                | PX-30R    | HX-711831      | Door side of posts, 24 in AFF                                                                    | GPI 2                              |
| RP-25  | SL-25                  | TL-2H     | LT-98124       | Top of W post                                                                                    | GPO 1 green, GPO 2 red, GPO 3 horn |
| IDF-2  | EDGE-02                | BX-310    | BW31-204417    | Rack U22. EdgeOS 10.1, 10.20.46.10. Broker and read filtering, passes counts to the linen system | SW-IDF2 port 12                    |

Eyes are wired dark-on: the input goes high when the beam is broken. Eyes, lights and horn run from the 24 VDC supply in the enclosure. Readers run on PoE only, so a tripped breaker takes out the eyes and lights but the reader stays up on the network. Stack lights: green is a good count, red is a short or unknown count. The horn sounds with red. EDGE-02 makes the call and the reader drives the output.

Bench readers RDR-21 and RDR-26 are on brackets under the bench, left rear, with no enclosure, eyes or lights. They cycle on their own timer.

#### 4. Acceptance run, 9 June

Contract figure is 99.5 percent of tags read at each read point, no strays.

| **RP** | **Load**                                                     | **Tags present** | **Tags read** | **Strays** |
|--------|--------------------------------------------------------------|------------------|---------------|------------|
| RP-21  | 200 new tags, written then read back                         | 200              | 200           | 0          |
| RP-22  | 300 folded bundles of 10 at 60 ft/min                        | 3,000            | 2,997         | 0          |
| RP-23  | 20 loaded carts, walked through                              | 7,640            | 7,625         | 0          |
| RP-24  | Same 20 carts, 10 out and 10 in                              | 7,640            | 7,619         | 0          |
| RP-25  | Same 20 carts, 10 out and 10 in, four carts staged at Door 7 | 7,640            | 7,612         | 0          |
| RP-26  | 100 single pieces laid on bench                              | 100              | 100           | 0          |

#### 5. Tags

Tag is the LT-70 textile laundry tag, heat-sealed in the hem corner. EPC Gen2v2, 96-bit EPC, 96-bit TID with a 48-bit serial. Encoded GRAI-96: filter value 0, company prefix 0861427 (7 digits, partition 5), five-digit asset type, serial number issued by the linen system. EPC bank is locked with the plant access password after writing, not permalocked. A. Castro holds the password in the vault.

| **Asset type** | **Item**           | **Asset type** | **Item**                |
|----------------|--------------------|----------------|-------------------------|
| 10010          | Sheet, flat        | 20020          | Scrub pant              |
| 10020          | Sheet, fitted knit | 20110          | Patient gown            |
| 10210          | Blanket, thermal   | 30010          | Surgical gown, reusable |
| 10220          | Blanket, bath      | 30110          | OR wrap and drape       |
| 20010          | Scrub top          |                |                         |

Three tags pulled from the acceptance load, as read:

| **Sample** | **Item in hand** | **EPC, hex**             |
|------------|------------------|--------------------------|
| S-1        | Sheet, flat      | 33143493CC09C6800000BC55 |
| S-2        | Patient gown     | 33143493CC13A3800001FD99 |
| S-3        | Surgical gown    | 33143493CC1D4E8000001E16 |

## ENG-DOC-014\_As-built\_records.docx

[Open the file](inputs/ENG-DOC-014_As-built_records.docx) · Word document, 38 KB

Trinity Basin Healthcare Linen Service, Plant Engineering. Rev 2, 6 May 2024.

#### 1. Purpose

An as-built record says what is installed, where it is, how it is connected and how it is set. A maintenance technician on nights should be able to replace any part from it without calling the installer. It is a record of the equipment. Operating and repair steps belong in the SOP series.

#### 2. What the record contains

| **Section**              | **Contents**                                                                                                                  |
|--------------------------|-------------------------------------------------------------------------------------------------------------------------------|
| Document control         | Number, revision, date, prepared by, checked by (Maintenance), approved by (Plant Engineering), and the source documents used |
| System description       | What the system does, its read points, and how data gets from tag to host                                                     |
| Connection diagram       | One page. Every reader with its switch port, antennas by port, and trigger and indicator devices by input and output          |
| Equipment by read point  | Make, model, serial number, location, mounting, antenna positions, cables, power source                                       |
| Connections and settings | Network, inputs and outputs, antenna power, air protocol settings, filters, triggers, firmware, data output                   |
| Radiated power           | For each antenna in use, see section 4                                                                                        |
| Tag data                 | Tag type, encoding, field layout, and one tag worked through from hex to its fields                                           |
| Baseline performance     | Results at acceptance, as a reference for later troubleshooting                                                               |
| Changes from design      | Each difference between the issued design and the finished installation, with the reason                                      |

#### 3. Equipment IDs

Type code, read point number, then port or letter. Types are RDR reader, ENC enclosure, ANT antenna, CBL antenna cable, PE photo-eye, SL stack light, SHD shield, EDGE edge controller, SPR spare. CBL-23-4 is the cable on port 4 of RDR-23. Number antennas and cables by the port they are landed on.

#### 4. Radiated power

- Give cable and connector loss, power at the antenna, and EIRP, in dB and dBm to one decimal place.

- Cable loss is the published 900 MHz figure times the length. Add 0.2 dB per cable for its two connectors.

- EIRP is power at the antenna plus the maker's maximum linear gain in dBi. Do not use the dBic figure.

- Limits under 47 CFR 15.247 for our antennas, all 6 dBi or less: 30.0 dBm at the antenna and 36.0 dBm EIRP.

#### 5. Conventions

- Inches and feet. Heights are to the center of the device, above finished floor (AFF).

- Locations use the bay shown on the plant plan.

- Dates are yyyy-mm-dd.

- Passwords and keys never go in a record. Say who holds them.

- Warranty end is the acceptance date plus the maker's term, same day of the month.

- Record numbers are RFID-AB-nnn for RFID systems. First issue is Rev 0.

## Equipment\_data\_26-0417.pdf

[Open the file](inputs/Equipment_data_26-0417.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Redbird Auto-ID Integration  |  Job 26-0417 submittal 03, equipment data  |  2026-03-25
Page 1
Equipment data, RFID Phase 2
Extracts from the makers' published data for the items supplied on job 26-0417. Trinity Basin Healthcare Linen Service,
Plant 1, Dallas.
1. Readers, Norvane
NR-440
NR-210
Antenna ports
4, RP-TNC female
2, RP-TNC female
Air protocol
EPC Gen2v2 / ISO 18000-63
EPC Gen2v2 / ISO 18000-63
Frequency, FCC region
902.75 to 927.25 MHz, 50 channels, hopping
902.75 to 927.25 MHz, 50 channels,
hopping
Transmit power at port
10.0 to 32.5 dBm in 0.25 dB steps on 802.3at.
30.0 dBm maximum on 802.3af
10.0 to 27.0 dBm in 0.25 dB steps
Best receive sensitivity
-90 dBm
-84 dBm
Power
PoE 802.3at (class 4), 25.5 W maximum. 24
VDC terminal, optional
PoE 802.3af (class 3), 12.9 W maximum
Network
1 x RJ-45, 10/100/1000
1 x RJ-45, 10/100/1000
Inputs and outputs
4 in, 4 out, opto-isolated, 5 to 30 VDC, 16-way
terminal block
2 in, 2 out, 5 to 24 VDC
Operating temperature
-20 to +55 C
0 to +50 C
Size and weight
9.1 x 7.6 x 1.6 in, 3.1 lb
5.5 x 4.3 x 1.2 in, 1.0 lb
Data output
MQTT over TLS, LLRP, HTTPS
MQTT over TLS, LLRP, HTTPS
Professional installation is required for settings above 30.0 dBm. The installer sets transmit power so that conducted power
at the antenna connector does not exceed 30 dBm with an antenna of up to 6 dBi.
2. Antennas, Caldera RF
CA-9025C panel
CA-NF12 bench pad
Use
Portals, tunnels
Near field, reads to about 8 in above the
pad
Frequency
902 to 928 MHz
902 to 928 MHz
Polarization
Circular, right hand
Near field loop
Gain
8.5 dBic
Not rated
Maximum linear gain, far field
5.5 dBi
-8.0 dBi
3 dB beamwidth
70 deg
Not rated
VSWR
1.3:1 maximum
1.5:1 maximum
Connector
N female
N female
Maximum input
10 W
2 W
Size and weight
10.2 x 10.2 x 1.3 in, 2.3 lb
12.0 x 8.0 x 0.6 in, 1.4 lb
Sealing
IP67
IP65

--- page 2 of 2 ---
Redbird Auto-ID Integration  |  Job 26-0417 submittal 03, equipment data  |  2026-03-25
Page 2
3. Antenna cable
Assemblies made up by Redbird, RP-TNC male at the reader end and N male at the antenna end.
LMR-240
LMR-400
Impedance
50 ohm
50 ohm
Attenuation at 450 MHz
5.3 dB per 100 ft
2.7 dB per 100 ft
Attenuation at 900 MHz
7.6 dB per 100 ft
3.9 dB per 100 ft
Attenuation at 1500 MHz
9.9 dB per 100 ft
5.1 dB per 100 ft
Outside diameter
0.240 in
0.405 in
Minimum bend radius, installation
0.75 in
1.00 in
4. Other devices
Item
Maker and model
Data
Photo-eye
Halden PX-30R
Polarized retro-reflective, range 0.3 to 16 ft, 10 to 30 VDC, PNP
output, light-on or dark-on by wiring, IP67, 3 in round reflector
Stack light
Lumatek TL-2
24 VDC, LED, green and red
Stack light with horn
Lumatek TL-2H
24 VDC, LED, green and red, 85 dB horn
Enclosure
Stanmore N4X-1412
14 x 12 x 8 in, NEMA 4X polycarbonate, 120 VAC in, 24 VDC
2.5 A supply on DIN rail, terminal strip
Edge controller
Brightwater BX-310
1U, 8 core, 32 GB, 2 x 480 GB SSD mirrored, 2 x 1G, 120 VAC
Laundry tag
LT-70
2.76 x 0.59 in, 200 wash cycles, 60 bar press, 902 to 928 MHz
5. Warranty terms
All terms run from the date of system acceptance.
Item
Term
Norvane readers
24 months
Caldera RF antennas, installed or spare
12 months
Halden photo-eyes
36 months
Lumatek stack lights
12 months
Stanmore enclosures
12 months
Brightwater edge controllers
36 months
Redbird cable assemblies and fabricated items
12 months
```

## RFID\_Phase2\_design\_schedule\_Rev1.xlsx

[Open the file](inputs/RFID_Phase2_design_schedule_Rev1.xlsx) · Excel workbook, 10 KB

**Sheet: Read points**

| Read point schedule |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Trinity Basin Healthcare Linen Service, Plant 1  \|  RFID Phase 2, clean side  \|  Issued for purchase and install 2026-03-18, Rev 1  \|  Redbird Auto-ID Integration job 26-0417 |   |   |   |   |   |   |   |   |
| Read point | Name | Purpose | Reader ID | Reader model | Antennas | Reader mounting | Power | Planned IP (VLAN 40) |
| RP-21 | Tagging bench | Write and lock new tags before first use | RDR-21 | NR-210 | 1 | Under bench, bracket | PoE injector at bench | 10.20.40.21 |
| RP-22 | Fold line tunnel | Count each folded bundle off fold line 2 | RDR-22 | NR-440 | 4 | Enclosure on tunnel frame | PoE from SW-IDF2 | 10.20.40.22 |
| RP-23 | Pack-out portal | Record which pieces go into which cart | RDR-23 | NR-440 | 4 | Enclosure on W post | PoE from SW-IDF2 | 10.20.40.23 |
| RP-24 | Dispatch Door 7 | Record carts out and empties or returns in | RDR-24 | NR-440 | 4 | Enclosure on W post | PoE from SW-IDF2 | 10.20.40.24 |
| RP-25 | Dispatch Door 8 | Record carts out and empties or returns in | RDR-25 | NR-440 | 4 | Enclosure on W post | PoE from SW-IDF2 | 10.20.40.25 |
| RP-26 | Repair bench | Identify single pieces for repair or write-off | RDR-26 | NR-210 | 2 | Under bench, bracket | PoE from SW-IDF2 | 10.20.40.26 |

**Sheet: Antennas and cables**

| Antenna and cable schedule |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Trinity Basin Healthcare Linen Service, Plant 1  \|  RFID Phase 2, clean side  \|  Issued for purchase and install 2026-03-18, Rev 1  \|  Redbird Auto-ID Integration job 26-0417 |   |   |   |   |   |   |   |   |   |
| Read point | Port | Antenna ID | Position | Antenna model | Center height, in AFF | Tilt, deg | Cable type | Cable length, ft | Tx power, dBm |
| RP-21 | 1 | ANT-21-1 | Under bench top, center | CA-NF12 | 33 | facing up | LMR-240 | 6 | 18 |
| RP-22 | 1 | ANT-22-1 | Top | CA-9025C | 66 | facing down | LMR-240 | 8 | 24 |
| RP-22 | 2 | ANT-22-2 | Left | CA-9025C | 48 | 0 | LMR-240 | 8 | 24 |
| RP-22 | 3 | ANT-22-3 | Right | CA-9025C | 48 | 0 | LMR-240 | 12 | 24 |
| RP-22 | 4 | ANT-22-4 | Bottom | CA-9025C | 30 | facing up | LMR-240 | 12 | 24 |
| RP-23 | 1 | ANT-23-1 | W lower | CA-9025C | 30 | 0 | LMR-240 | 15 | 30 |
| RP-23 | 2 | ANT-23-2 | W upper | CA-9025C | 62 | 15 down | LMR-240 | 15 | 30 |
| RP-23 | 3 | ANT-23-3 | E lower | CA-9025C | 30 | 0 | LMR-240 | 25 | 30 |
| RP-23 | 4 | ANT-23-4 | E upper | CA-9025C | 62 | 15 down | LMR-240 | 25 | 30 |
| RP-24 | 1 | ANT-24-1 | W lower | CA-9025C | 30 | 0 | LMR-240 | 15 | 31 |
| RP-24 | 2 | ANT-24-2 | W upper | CA-9025C | 66 | 15 down | LMR-240 | 15 | 31 |
| RP-24 | 3 | ANT-24-3 | E lower | CA-9025C | 30 | 0 | LMR-400 | 35 | 31.5 |
| RP-24 | 4 | ANT-24-4 | E upper | CA-9025C | 66 | 15 down | LMR-400 | 35 | 31.5 |
| RP-25 | 1 | ANT-25-1 | W lower | CA-9025C | 30 | 0 | LMR-240 | 15 | 31 |
| RP-25 | 2 | ANT-25-2 | W upper | CA-9025C | 66 | 15 down | LMR-240 | 15 | 31 |
| RP-25 | 3 | ANT-25-3 | E lower | CA-9025C | 30 | 0 | LMR-400 | 35 | 31.5 |
| RP-25 | 4 | ANT-25-4 | E upper | CA-9025C | 66 | 15 down | LMR-400 | 35 | 31.5 |
| RP-26 | 1 | ANT-26-1 | Under bench top, center | CA-NF12 | 33 | facing up | LMR-240 | 6 | 20 |
| RP-26 | 2 | ANT-26-2 | Overhead, center | CA-9025C | 72 | facing down | LMR-240 | 10 | 22 |

**Sheet: Triggers and indicators**

| Trigger and indicator schedule |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Trinity Basin Healthcare Linen Service, Plant 1  \|  RFID Phase 2, clean side  \|  Issued for purchase and install 2026-03-18, Rev 1  \|  Redbird Auto-ID Integration job 26-0417 |   |   |   |   |   |   |
| Read point | Device ID | Device | Model | Reader I/O | Position | Setting |
| RP-22 | PE-22-A | Photo-eye | PX-30R | GPI 1 | 6 in upstream of antenna plane, 4 in above belt | Stop 1.5 s after eye clears |
| RP-22 | SL-22 | Stack light, 2 color | TL-2 | GPO 1 green, GPO 2 red | Tunnel frame, operator side |   |
| RP-23 | PE-23-A | Photo-eye | PX-30R | GPI 1 | Plant side of posts, 24 in AFF | Stop 3.0 s after both eyes clear |
| RP-23 | PE-23-B | Photo-eye | PX-30R | GPI 2 | Staging side of posts, 24 in AFF | as above |
| RP-23 | SL-23 | Stack light, 2 color with horn | TL-2H | GPO 1 green, GPO 2 red, GPO 3 horn | Top of W post |   |
| RP-24 | PE-24-A | Photo-eye | PX-30R | GPI 1 | Plant side of posts, 24 in AFF | Stop 3.0 s after both eyes clear |
| RP-24 | PE-24-B | Photo-eye | PX-30R | GPI 2 | Door side of posts, 24 in AFF | as above |
| RP-24 | SL-24 | Stack light, 2 color with horn | TL-2H | GPO 1 green, GPO 2 red, GPO 3 horn | Top of W post |   |
| RP-25 | PE-25-A | Photo-eye | PX-30R | GPI 1 | Plant side of posts, 24 in AFF | Stop 3.0 s after both eyes clear |
| RP-25 | PE-25-B | Photo-eye | PX-30R | GPI 2 | Door side of posts, 24 in AFF | as above |
| RP-25 | SL-25 | Stack light, 2 color with horn | TL-2H | GPO 1 green, GPO 2 red, GPO 3 horn | Top of W post |   |

**Sheet: Reader settings**

| Planned reader settings |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Trinity Basin Healthcare Linen Service, Plant 1  \|  RFID Phase 2, clean side  \|  Issued for purchase and install 2026-03-18, Rev 1  \|  Redbird Auto-ID Integration job 26-0417 |   |   |   |   |   |   |
| Reader ID | Firmware | Mode | Session | Target | Tag filter | Output |
| RDR-21 | 2.8.0 | M4\_250k | S0 | dual | none | MQTT to EDGE-02, linen/clean/rp21/reads |
| RDR-22 | 4.1.3 | M2\_320k | S1 | single\_A | TBHLS tags only | MQTT to EDGE-02, linen/clean/rp22/reads |
| RDR-23 | 4.1.3 | M4\_250k | S2 | single\_A | TBHLS tags only | MQTT to EDGE-02, linen/clean/rp23/reads |
| RDR-24 | 4.1.3 | M4\_250k | S1 | single\_A | TBHLS tags only | MQTT to EDGE-02, linen/clean/rp24/reads |
| RDR-25 | 4.1.3 | M4\_250k | S1 | single\_A | TBHLS tags only | MQTT to EDGE-02, linen/clean/rp25/reads |
| RDR-26 | 2.8.0 | M4\_250k | S0 | dual | TBHLS tags only | MQTT to EDGE-02, linen/clean/rp26/reads |

## RFID\_equipment\_register.xlsx

[Open the file](inputs/RFID_equipment_register.xlsx) · Excel workbook, 9 KB

**Sheet: Register**

| Equip ID | Description | Read point | Manufacturer | Model | Serial no. | Location | Mounting | Connected to | Port / circuit | IP address | MAC address | Firmware | Install date | Warranty end | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EDGE-01 | Edge controller | RP-11, RP-12 | Brightwater | BX-300 | BW30-118203 | IDF-1 | Rack, U14 | SW-IDF1 | 3 | 10.20.40.10 | 3C:EC:EF:60:71:A2 | EdgeOS 9.2 | 2024-07-29 | 2027-08-14 | In service |
| RDR-11 | Reader, 4-port | RP-11 | Norvane | NR-440 | N4-240455 | Bay A4, soil Door 2 | In ENC-11 | SW-IDF1 | 7 | 10.20.40.11 | 8C:3A:71:43:10:08 | 4.1.3 | 2024-07-30 | 2026-08-14 | In service |
| ENC-11 | Enclosure with 24 VDC supply | RP-11 | Stanmore | N4X-1412 |   | Bay A4, soil Door 2 | W post, 54 in AFF | LP-1A | ckt 8 |   |   |   | 2024-07-30 | 2025-08-14 | In service |
| ANT-11-1 | Antenna, circular panel | RP-11 | Caldera RF | CA-9025C | C25-22014 | Bay A4, soil Door 2 | W lower | RDR-11 | 1 |   |   |   | 2024-07-30 | 2025-08-14 | In service |
| ANT-11-2 | Antenna, circular panel | RP-11 | Caldera RF | CA-9025C | C25-22015 | Bay A4, soil Door 2 | W upper | RDR-11 | 2 |   |   |   | 2024-07-30 | 2025-08-14 | In service |
| ANT-11-3 | Antenna, circular panel | RP-11 | Caldera RF | CA-9025C | C25-22017 | Bay A4, soil Door 2 | E lower | RDR-11 | 3 |   |   |   | 2024-07-30 | 2025-08-14 | Removed |
| ANT-11-3 | Antenna, circular panel | RP-11 | Caldera RF | CA-9025C | C25-37750 | Bay A4, soil Door 2 | E lower | RDR-11 | 3 |   |   |   | 2025-11-04 | 2026-11-04 | In service |
| ANT-11-4 | Antenna, circular panel | RP-11 | Caldera RF | CA-9025C | C25-22018 | Bay A4, soil Door 2 | E upper | RDR-11 | 4 |   |   |   | 2024-07-30 | 2025-08-14 | In service |
| CBL-11-1 | Antenna cable | RP-11 | Redbird | LMR-240, 15 ft |   | Bay A4, soil Door 2 | Post and header raceway | RDR-11 to ANT-11-1 | 1 |   |   |   | 2024-07-30 | 2025-08-14 | In service |
| CBL-11-2 | Antenna cable | RP-11 | Redbird | LMR-240, 15 ft |   | Bay A4, soil Door 2 | Post and header raceway | RDR-11 to ANT-11-2 | 2 |   |   |   | 2024-07-30 | 2025-08-14 | In service |
| CBL-11-3 | Antenna cable | RP-11 | Redbird | LMR-400, 35 ft |   | Bay A4, soil Door 2 | Post and header raceway | RDR-11 to ANT-11-3 | 3 |   |   |   | 2024-07-30 | 2025-08-14 | In service |
| CBL-11-4 | Antenna cable | RP-11 | Redbird | LMR-400, 35 ft |   | Bay A4, soil Door 2 | Post and header raceway | RDR-11 to ANT-11-4 | 4 |   |   |   | 2024-07-30 | 2025-08-14 | In service |
| PE-11-A | Photo-eye | RP-11 | Halden | PX-30R | HX-604411 | Bay A4, soil Door 2 | Dock side of posts, 24 in AFF | RDR-11 | GPI 1 |   |   |   | 2024-07-30 | 2027-08-14 | In service |
| PE-11-B | Photo-eye | RP-11 | Halden | PX-30R | HX-604412 | Bay A4, soil Door 2 | Plant side of posts, 24 in AFF | RDR-11 | GPI 2 |   |   |   | 2024-07-30 | 2027-08-14 | In service |
| SL-11 | Stack light, 2 color with horn | RP-11 | Lumatek | TL-2H | LT-90213 | Bay A4, soil Door 2 | Top of W post | RDR-11 | GPO 1-3 |   |   |   | 2024-07-30 | 2025-08-14 | In service |
| RDR-12 | Reader, 4-port | RP-12 | Norvane | NR-440 | N4-240459 | Bay B2, soil sort conveyor | In ENC-12 | SW-IDF1 | 8 | 10.20.40.12 | 8C:3A:71:43:10:0C | 4.1.3 | 2024-08-01 | 2026-08-14 | In service |
| ENC-12 | Enclosure with 24 VDC supply | RP-12 | Stanmore | N4X-1412 |   | Bay B2, soil sort conveyor | Conveyor frame | LP-1A | ckt 10 |   |   |   | 2024-08-01 | 2025-08-14 | In service |
| ANT-12-1 | Antenna, circular panel | RP-12 | Caldera RF | CA-9025C | C25-22021 | Bay B2, soil sort conveyor | Top | RDR-12 | 1 |   |   |   | 2024-08-01 | 2025-08-14 | In service |
| ANT-12-2 | Antenna, circular panel | RP-12 | Caldera RF | CA-9025C | C25-22022 | Bay B2, soil sort conveyor | Left | RDR-12 | 2 |   |   |   | 2024-08-01 | 2025-08-14 | In service |
| ANT-12-3 | Antenna, circular panel | RP-12 | Caldera RF | CA-9025C | C25-22023 | Bay B2, soil sort conveyor | Right | RDR-12 | 3 |   |   |   | 2024-08-01 | 2025-08-14 | In service |
| ANT-12-4 | Antenna, circular panel | RP-12 | Caldera RF | CA-9025C | C25-22026 | Bay B2, soil sort conveyor | Bottom | RDR-12 | 4 |   |   |   | 2024-08-01 | 2025-08-14 | In service |
| CBL-12-1 | Antenna cable | RP-12 | Redbird | LMR-240, 8 ft |   | Bay B2, soil sort conveyor | Conveyor frame | RDR-12 to ANT-12-1 | 1 |   |   |   | 2024-08-01 | 2025-08-14 | In service |
| CBL-12-2 | Antenna cable | RP-12 | Redbird | LMR-240, 8 ft |   | Bay B2, soil sort conveyor | Conveyor frame | RDR-12 to ANT-12-2 | 2 |   |   |   | 2024-08-01 | 2025-08-14 | In service |
| CBL-12-3 | Antenna cable | RP-12 | Redbird | LMR-240, 12 ft |   | Bay B2, soil sort conveyor | Conveyor frame | RDR-12 to ANT-12-3 | 3 |   |   |   | 2024-08-01 | 2025-08-14 | In service |
| CBL-12-4 | Antenna cable | RP-12 | Redbird | LMR-240, 12 ft |   | Bay B2, soil sort conveyor | Conveyor frame | RDR-12 to ANT-12-4 | 4 |   |   |   | 2024-08-01 | 2025-08-14 | In service |
| PE-12-A | Photo-eye | RP-12 | Halden | PX-30R | HX-604419 | Bay B2, soil sort conveyor | Infeed, 4 in above belt | RDR-12 | GPI 1 |   |   |   | 2024-08-01 | 2027-08-14 | In service |
| SL-12 | Stack light, 2 color | RP-12 | Lumatek | TL-2 | LT-88140 | Bay B2, soil sort conveyor | Conveyor frame, operator side | RDR-12 | GPO 1-2 |   |   |   | 2024-08-01 | 2025-08-14 | In service |

… (more columns in the original file)

**Sheet: Notes**

- RFID equipment register, Plant 1
- Kept by Plant Engineering. Loaded to the maintenance system as one row per equipment ID, so keep the column order and headings.
- Phase 1 rows entered 2024-08-16 from RFID-AB-001. Phase 1 accepted 2024-08-14.
- Dates are yyyy-mm-dd.
- Status is one of: In service, Spare, Removed.
- A part replaced after acceptance keeps its row, marked Removed. The new part gets its own row under the same ID.
- A part rejected before acceptance gets no row. Say so in the Notes of the unit that went in instead.
- A spare takes the ID SPR- and a three-digit number, starting at SPR-001, with its shelf as the location.
- Cables carry the length and type in the Model column. They have no serial number.
- Last change: 2025-11-05, M. Peters, ANT-11-3.

## SW-IDF2\_port\_list\_2026-06-09.csv

[Open the file](inputs/SW-IDF2_port_list_2026-06-09.csv) · CSV table, 1 KB

| Port | Description | VLAN | Speed | PoE mode | PoE draw W | MAC | Jack | Status |
|---|---|---|---|---|---|---|---|---|
| 1 | AP-CLEAN-01 | 20 | 1G | 802.3at | 14.2 | B4:7A:F1:02:9C:11 | IDF2-D01 | up |
| 2 | AP-CLEAN-02 | 20 | 1G | 802.3at | 13.8 | B4:7A:F1:02:9C:3E | IDF2-D02 | up |
| 3 | AP-DISP-01 | 20 | 1G | 802.3at | 14.6 | B4:7A:F1:02:A0:07 | IDF2-D03 | up |
| 4 | CAM-DOCK-07 | 30 | 100M | 802.3af | 5.1 | 00:40:8C:E1:22:90 | IDF2-D04 | up |
| 5 | CAM-DOCK-08 | 30 | 100M | 802.3af | 5.0 | 00:40:8C:E1:22:97 | IDF2-D05 | up |
| 6 | CAM-CLEAN-N | 30 | 100M | 802.3af | 4.9 | 00:40:8C:E1:31:0A | IDF2-D06 | up |
| 7 | Time clock, clean entry | 20 | 100M | 802.3af | 6.3 | 00:25:5C:17:40:2B | IDF2-D07 | up |
| 8 | Label prn LP-DISP-1 | 20 | 100M | off |   | AC:3F:A4:55:10:6D | IDF2-D08 | up |
| 9 | RDR-21 Tagging bench | 46 | 1G | 802.3af | 7.4 | 8C:3A:71:20:5E:14 | IDF2-D09 | up |
| 10 | RDR-26 Repair bench | 46 | 1G | 802.3af | 7.6 | 8C:3A:71:20:5E:1B | IDF2-D10 | up |
| 11 | Free | 1 |   | 802.3af |   |   | IDF2-D11 | down |
| 12 | EDGE-02 | 46 | 1G | off |   | 3C:EC:EF:71:08:D4 | IDF2-D12 | up |
| 13 | Free | 1 |   | 802.3af |   |   | IDF2-D13 | down |
| 14 | RDR-22 Fold line tunnel | 46 | 1G | 802.3at | 17.1 | 8C:3A:71:44:0B:72 | IDF2-D14 | up |
| 15 | RDR-23 Pack-out portal | 46 | 1G | 802.3at | 19.6 | 8C:3A:71:44:0B:75 | IDF2-D15 | up |
| 16 | Free (was RDR-24, moved to 17 on 21 May) | 46 |   | 802.3at |   |   | IDF2-D16 | down |
| 17 | RDR-24 Dispatch Door 7 | 46 | 1G | 802.3at | 20.8 | 8C:3A:71:44:1D:2A | IDF2-D17 | up |
| 18 | RDR-25 Dispatch Door 8 | 46 | 1G | 802.3at | 19.2 | 8C:3A:71:44:0B:79 | IDF2-D18 | up |
| 19 | Free | 1 |   | 802.3af |   |   | IDF2-D19 | down |
| 20 | Free | 1 |   | 802.3af |   |   | IDF2-D20 | down |
| 21 | Free | 1 |   | 802.3af |   |   | IDF2-D21 | down |
| 22 | Free | 1 |   | 802.3af |   |   | IDF2-D22 | down |
| 23 | Uplink spare | 1 |   | off |   |   |   | down |
| 24 | Uplink to SW-CORE-1 | trunk 1,20,30,46 | 10G | off |   |   |   | up |

## reader\_config\_export\_2026-06-09.json

[Open the file](inputs/reader_config_export_2026-06-09.json) · JSON data, 14 KB

```
{
  "export": {
    "tool": "NR Fleet Manager 3.6",
    "taken_utc": "2026-06-09T21:42:08Z",
    "taken_by": "fvargas",
    "group": "TBHLS-CLEAN",
    "reader_count": 6
  },
  "readers": [
    {
      "hostname": "rdr-21",
      "description": "RP-21 Tagging bench",
      "model": "NR-210",
      "serial": "N2-260311",
      "mac": "8C:3A:71:20:5E:14",
      "firmware": "2.8.0",
      "uptime_s": 380211,
      "network": {
        "mode": "static",
        "ip": "10.20.46.21",
        "mask": "255.255.255.0",
        "gateway": "10.20.46.1",
        "ntp": "10.20.0.10",
        "vlan_note": "access port, untagged"
      },
      "region": {
        "name": "FCC_902_928",
        "hopping": true,
        "channels": 50
      },
      "antennas": [
        {
          "port": 1,
          "enabled": true,
          "name": "ANT-21-1 Under bench top, center",
          "tx_power_dbm": 18.0,
          "rx_threshold_dbm": null
        },
        {
          "port": 2,
          "enabled": false,
          "name": "UNUSED - capped",
          "tx_power_dbm": null,
          "rx_threshold_dbm": null
        }
      ],
      "gen2": {
        "mode": "M4_250k",
        "session": "S0",
        "target": "dual",
        "population_estimate": 8
      },
      "filter": null,
      "gpi": {},
      "gpo": {},
      "start_trigger": {
        "type": "periodic",
        "on_ms": 500,
        "off_ms": 250
      },
      "stop_trigger": {
        "type": "duration",
        "ms": 500
      },
      "output": {
        "protocol": "mqtt_tls",
        "broker": "10.20.46.10",
        "port": 8883,
        "topic": "linen/clean/rp21/reads",
        "qos": 1,
        "dedupe_ms": 0,
        "username": "rdr21",
        "password": "********"
      },
      "fields": [
        "epc",
        "antenna",
        "rssi",
        "first_seen",
        "last_seen",
        "count",
        "tid"
      ]
    },
    {
      "hostname": "rdr-22",
      "description": "RP-22 Fold line tunnel",
      "model": "NR-440",
      "serial": "N4-260874",
      "mac": "8C:3A:71:44:0B:72",
      "firmware": "4.2.1",
      "uptime_s": 362840,
      "network": {
        "mode": "static",
        "ip": "10.20.46.22",
        "mask": "255.255.255.0",
        "gateway": "10.20.46.1",
        "ntp": "10.20.0.10",
        "vlan_note": "access port, untagged"
      },
      "region": {
        "name": "FCC_902_928",
        "hopping": true,
        "channels": 50
      },
      "antennas": [
        {
          "port": 1,
          "enabled": true,
          "name": "ANT-22-1 Top",
          "tx_power_dbm": 24.0,
          "rx_threshold_dbm": -72
        },
        {
          "port": 2,
          "enabled": true,
          "name": "ANT-22-2 Left",
          "tx_power_dbm": 24.0,
          "rx_threshold_dbm": -72
        },
        {
          "port": 3,
          "enabled": true,
          "name": "ANT-22-3 Right",
          "tx_power_dbm": 24.0,
          "rx_threshold_dbm": -72
        },
        {
          "port": 4,
          "enabled": true,
          "name": "ANT-22-4 Bottom",
          "tx_power_dbm": 22.5,
          "rx_threshold_dbm": -72
        }
      ],
      "gen2": {
        "mode": "M2_320k",
        "session": "S1",
        "target": "single_A",
        "population_estimate": 32
      },
      "filter": {
        "action": "report_match_only",
        "memory_bank": "EPC",
        "bit_pointer": 32,
        "bit_length": 38,
        "mask_hex": "33143493CC"
      },
      "gpi": {
        "1": {
          "name": "PE-22-A",
          "debounce_ms": 20
        }
      },
      "gpo": {
        "1": "SL-22 green",
        "2": "SL-22 red"
      },
      "start_trigger": {
        "type": "gpi",
        "any_high": [
          1
        ]
      },
      "stop_trigger": {
        "type": "gpi_low_hold",
        "gpi": [
          1
        ],
        "hold_ms": 2500
      },
      "output": {
        "protocol": "mqtt_tls",
        "broker": "10.20.46.10",
        "port": 8883,
        "topic": "linen/clean/rp22/reads",
        "qos": 1,
        "dedupe_ms": 1000,
        "username": "rdr22",
        "password": "********"
      },
      "fields": [
        "epc",
        "antenna",
        "rssi",
        "first_seen",
        "last_seen",
        "count"
      ]
    },
    {
      "hostname": "rdr-23",
      "description": "RP-23 Pack-out portal",
      "model": "NR-440",
      "serial": "N4-260877",
      "mac": "8C:3A:71:44:0B:75",
      "firmware": "4.2.1",
      "uptime_s": 362795,
      "network": {
        "mode": "static",
        "ip": "10.20.46.23",
        "mask": "255.255.255.0",
        "gateway": "10.20.46.1",
        "ntp": "10.20.0.10",
        "vlan_note": "access port, untagged"
      },
      "region": {
        "name": "FCC_902_928",
        "hopping": true,
        "channels": 50
      },
      "antennas": [
        {
          "port": 1,
          "enabled": true,
          "name": "ANT-23-1 W lower",
          "tx_power_dbm": 30.0,
          "rx_threshold_dbm": null
        },
        {
          "port": 2,
          "enabled": true,
          "name": "ANT-23-2 W upper",
          "tx_power_dbm": 30.0,
          "rx_threshold_dbm": null
        },
        {
          "port": 3,
          "enabled": true,
          "name": "ANT-23-3 E lower",
          "tx_power_dbm": 30.0,
          "rx_threshold_dbm": null
        },
        {
          "port": 4,
          "enabled": true,
          "name": "ANT-23-4 E upper",
          "tx_power_dbm": 30.0,
          "rx_threshold_dbm": null
        }
      ],
      "gen2": {
        "mode": "M4_250k",
        "session": "S2",
        "target": "single_A",
        "population_estimate": 400
      },
      "filter": {
        "action": "report_match_only",
        "memory_bank": "EPC",
        "bit_pointer": 32,
        "bit_length": 38,
        "mask_hex": "33143493CC"
      },
      "gpi": {
        "1": {
          "name": "PE-23-A",
          "debounce_ms": 50
        },
        "2": {
          "name": "PE-23-B",
          "debounce_ms": 50
        }
      },
      "gpo": {
        "1": "SL-23 green",
        "2": "SL-23 red",
        "3": "SL-23 horn"
      },
      "start_trigger": {
        "type": "gpi",
        "any_high": [
          1,
          2
        ]
      },
      "stop_trigger": {
        "type": "gpi_low_hold",
        "gpi": [
          1,
          2
        ],
        "hold_ms": 3000
      },
      "output": {
        "protocol": "mqtt_tls",
        "broker": "10.20.46.10",
        "port": 8883,
        "topic": "linen/clean/rp23/reads",
        "qos": 1,
        "dedupe_ms": 5000,
        "username": "rdr23",
        "password": "********"
      },
      "fields": [
        "epc",
        "antenna",
        "rssi",
        "first_seen",
        "last_seen",
        "count"
      ]
    },
    {
      "hostname": "rdr-24",
      "description": "RP-24 Dispatch Door 7",
      "model": "NR-440",
      "serial": "N4-261309",
      "mac": "8C:3A:71:44:1D:2A",
      "firmware": "4.2.1",
      "uptime_s": 362702,
      "network": {
        "mode": "static",
        "ip": "10.20.46.24",
        "mask": "255.255.255.0",
        "gateway": "10.20.46.1",
        "ntp": "10.20.0.10",
        "vlan_note": "access port, untagged"
      },
      "region": {
        "name": "FCC_902_928",
        "hopping": true,
        "channels": 50
      },
      "antennas": [
        {
          "port": 1,
          "enabled": true,
          "name": "ANT-24-1 W lower",
          "tx_power_dbm": 31.0,
          "rx_threshold_dbm": -72
        },
        {
          "port": 2,
          "enabled": true,
          "name": "ANT-24-2 W upper",
          "tx_power_dbm": 31.0,
          "rx_threshold_dbm": -72
        },
        {
          "port": 3,
          "enabled": true,
          "name": "ANT-24-3 E upper",
          "tx_power_dbm": 31.5,
          "rx_threshold_dbm": -72
        },
        {
          "port": 4,
          "enabled": true,
          "name": "ANT-24-4 E lower",
          "tx_power_dbm": 31.5,
          "rx_threshold_dbm": -72
        }
      ],
      "gen2": {
        "mode": "M4_250k",
        "session": "S2",
        "target": "single_A",
        "population_estimate": 400
      },
      "filter": {
        "action": "report_match_only",
        "memory_bank": "EPC",
        "bit_pointer": 32,
        "bit_length": 38,
        "mask_hex": "33143493CC"
      },
      "gpi": {
        "1": {
          "name": "PE-24-A",
          "debounce_ms": 50
        },
        "2": {
          "name": "PE-24-B",
          "debounce_ms": 50
        }
      },
      "gpo": {
        "1": "SL-24 green",
        "2": "SL-24 red",
        "3": "SL-24 horn"
      },
      "start_trigger": {
        "type": "gpi",
        "any_high": [
          1,
          2
        ]
      },
      "stop_trigger": {
        "type": "gpi_low_hold",
        "gpi": [
          1,
          2
        ],
        "hold_ms": 3000
      },
      "output": {
        "protocol": "mqtt_tls",
        "broker": "10.20.46.10",
        "port": 8883,
        "topic": "linen/clean/rp24/reads",
        "qos": 1,
        "dedupe_ms": 5000,
        "username": "rdr24",
        "password": "********"
      },
      "fields": [
        "epc",
        "antenna",
        "rssi",
        "first_seen",
        "last_seen",
        "count"
      ]
    },
    {
      "hostname": "rdr-25",
      "description": "RP-25 Dispatch Door 8",
      "model": "NR-440",
      "serial": "N4-260881",
      "mac": "8C:3A:71:44:0B:79",
      "firmware": "4.2.1",
      "uptime_s": 361984,
      "network": {
        "mode": "static",
        "ip": "10.20.46.25",
        "mask": "255.255.255.0",
        "gateway": "10.20.46.1",
        "ntp": "10.20.0.10",
        "vlan_note": "access port, untagged"
      },
      "region": {
        "name": "FCC_902_928",
        "hopping": true,
        "channels": 50
      },
      "antennas": [
        {
          "port": 1,
          "enabled": true,
          "name": "ANT-25-1 W lower",
          "tx_power_dbm": 30.0,
          "rx_threshold_dbm": -72
        },
        {
          "port": 2,
          "enabled": true,
          "name": "ANT-25-2 W upper",
          "tx_power_dbm": 30.0,
          "rx_threshold_dbm": -72
        },
        {
          "port": 3,
          "enabled": true,
          "name": "ANT-25-3 E lower",
          "tx_power_dbm": 27.0,
          "rx_threshold_dbm": -72
        },
        {
          "port": 4,
          "enabled": true,
          "name": "ANT-25-4 E upper",
          "tx_power_dbm": 27.0,
          "rx_threshold_dbm": -72
        }
      ],
      "gen2": {
        "mode": "M4_250k",
        "session": "S2",
        "target": "single_A",
        "population_estimate": 400
      },
      "filter": {
        "action": "report_match_only",
        "memory_bank": "EPC",
        "bit_pointer": 32,
        "bit_length": 38,
        "mask_hex": "33143493CC"
      },
      "gpi": {
        "1": {
          "name": "PE-25-A",
          "debounce_ms": 50
        },
        "2": {
          "name": "PE-25-B",
          "debounce_ms": 50
        }
      },
      "gpo": {
        "1": "SL-25 green",
        "2": "SL-25 red",
        "3": "SL-25 horn"
      },
      "start_trigger": {
        "type": "gpi",
        "any_high": [
          1,
          2
        ]
      },
      "stop_trigger": {
        "type": "gpi_low_hold",
        "gpi": [
          1,
          2
        ],
        "hold_ms": 3000
      },
      "output": {
        "protocol": "mqtt_tls",
        "broker": "10.20.46.10",
        "port": 8883,
        "topic": "linen/clean/rp25/reads",
        "qos": 1,
        "dedupe_ms": 5000,
        "username": "rdr25",
        "password": "********"
      },
      "fields": [
        "epc",
        "antenna",
        "rssi",
        "first_seen",
        "last_seen",
        "count"
      ]
    },
    {

… (the rest is in the original file)
```
