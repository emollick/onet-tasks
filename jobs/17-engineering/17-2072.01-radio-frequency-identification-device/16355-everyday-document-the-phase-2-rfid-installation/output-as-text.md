# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RFID-AB-002\_Rev0\_As-built\_RFID\_Phase2.docx

[Open the file](output/RFID-AB-002_Rev0_As-built_RFID_Phase2.docx) · Word document, 906 KB

#### 1. Document control

| **Record number**     | RFID-AB-002                                                                       |
|-----------------------|-----------------------------------------------------------------------------------|
| **Revision and date** | Rev 0, 2026-06-22. First issue                                                    |
| **Covers**            | Read points RP-21 to RP-26 and edge controller EDGE-02, Plant 1, Dallas           |
| **Installed by**      | Redbird Auto-ID Integration, job 26-0417                                          |
| **Accepted**          | 2026-06-09. Settings in this record are as exported that day                      |
| **Replacement parts** | Serial numbers, warranty dates and spares are also in the RFID equipment register |

| **Role**                            | **Name**                                 | **Signature** | **Date** |
|-------------------------------------|------------------------------------------|---------------|----------|
| **Prepared by**                     | Leticia Cruz, RFID Systems Specialist    |               |          |
| **Checked by (Maintenance)**        | Mark Peters, Maintenance                 |               |          |
| **Approved by (Plant Engineering)** | Gerald Duncan, Plant Engineering Manager |               |          |

**Contents**

[1. Document control [1](#document-control)](#document-control)

[2. System description [2](#system-description)](#system-description)

[3. Connection diagram [4](#connection-diagram)](#connection-diagram)

[4. Equipment by read point [5](#equipment-by-read-point)](#equipment-by-read-point)

[5. Connections and settings [8](#connections-and-settings)](#connections-and-settings)

[6. Radiated power [11](#radiated-power)](#radiated-power)

[7. Tag data [11](#tag-data)](#tag-data)

[8. Baseline performance [12](#baseline-performance)](#baseline-performance)

[9. Changes from design [13](#changes-from-design)](#changes-from-design)

##### Source documents

| **Document**                                          | **Date**          | **Used for**                                                                       |
|-------------------------------------------------------|-------------------|------------------------------------------------------------------------------------|
| **Commissioning log, Redbird job 26-0417, F. Vargas** | Final, 2026-06-09 | Antennas, cables, devices, circuits, acceptance results, tags, reasons for changes |
| **Reader configuration export, NR Fleet Manager 3.6** | 2026-06-09        | Serial numbers, network, power, protocol, trigger, filter and output settings      |
| **SW-IDF2 port list, A. Castro**                      | 2026-06-09        | Switch ports, jacks, PoE, VLAN                                                     |
| **Plan A-102 Rev C, Clean side plan**                 | 2026-06-10        | Bay locations                                                                      |
| **Equipment data, Redbird submittal 03**              | 2026-03-25        | Ratings, cable loss, antenna gain, warranty terms                                  |
| **RFID Phase 2 design schedule, Rev 1**               | 2026-03-18        | Section 9 only                                                                     |
| **ENG-DOC-014 Rev 2, As-built equipment records**     | 2024-05-06        | Contents and conventions                                                           |

##### Not recorded at acceptance

These items are not in any source document. They are left open here so nobody relies on a guess.

| **Item**                         | **What is missing**                                                                                                                                                     |
|----------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Reader passwords**             | Who holds the MQTT account passwords and the NR Fleet Manager login. The export shows the passwords masked                                                              |
| **EDGE-02**                      | The rack outlet or circuit that feeds it, its gateway and time server, where its configuration is backed up, and the address and method of its link to the linen system |
| **Photo-eyes at RP-22 to RP-25** | Which post or frame side holds each eye and which holds its reflector                                                                                                   |
| **Enclosures ENC-22 to ENC-25**  | Serial numbers. The log leaves them blank                                                                                                                               |

#### 2. System description

The system reads the laundry tag in each clean linen item at six points between tagging and the dispatch doors. The edge controller, EDGE-02, turns the reads into counts and passes them to the linen system.

| **Read point**             | **Bay** | **What it reads**                           | **Reader** | **SW-IDF2 port** | **Reader IP** | **Breaker, eyes and lights** | **See** |
|----------------------------|---------|---------------------------------------------|------------|------------------|---------------|------------------------------|---------|
| **RP-21 Tagging bench**    | E2      | New tags, as they are written and read back | RDR-21     | 9                | 10.20.46.21   | None fitted                  | 4.2     |
| **RP-22 Fold line tunnel** | G3      | Folded bundles on fold line 2               | RDR-22     | 14               | 10.20.46.22   | LP-2C ckt 11                 | 4.3     |
| **RP-23 Pack-out portal**  | H4      | Loaded carts leaving pack-out               | RDR-23     | 15               | 10.20.46.23   | LP-2C ckt 13                 | 4.4     |
| **RP-24 Dispatch Door 7**  | G5      | Carts out and in at Door 7                  | RDR-24     | 17               | 10.20.46.24   | LP-2D ckt 4                  | 4.5     |
| **RP-25 Dispatch Door 8**  | H5      | Carts out and in at Door 8                  | RDR-25     | 18               | 10.20.46.25   | LP-2D ckt 6                  | 4.6     |
| **RP-26 Repair bench**     | F2      | Single pieces at the repair bench           | RDR-26     | 10               | 10.20.46.26   | None fitted                  | 4.7     |
| **EDGE-02**                | J1      | Host link for all six                       |            | 12               | 10.20.46.10   | Not recorded                 | 4.1     |

##### From tag to host

1.  **Trigger.** At RP-22 to RP-25 a load breaks a photo-eye beam and the reader starts. The two bench readers cycle on their own timer.

2.  **Read.** The reader powers its antennas and collects tag EPCs. All readers except RDR-21 drop tags that are not Trinity Basin tags.

3.  **Send.** The reader publishes its reads by MQTT over TLS to EDGE-02, through switch SW-IDF2 on VLAN 46.

4.  **Count.** EDGE-02 filters the reads and passes counts to the linen system.

5.  **Signal.** EDGE-02 decides whether the count is good and the reader drives the stack light. Green is a good count. Red is a short or unknown count. The horn at RP-23, RP-24 and RP-25 sounds with red.

##### What depends on what

- **Panel breakers.** Readers run on PoE only. If a breaker in the table above trips, that read point loses its eyes, lights and horn, but the reader still shows on the network. With no power the eyes cannot send a start signal, so no reads begin.

- **SW-IDF2.** It powers all six readers and carries EDGE-02. If it is down, no read point works.

- **EDGE-02.** All six readers report to it, and it decides every light. If it is down, readers stay on the network but no counts reach the linen system.

(picture: Clean side plan: RP-21 in bay E2, RP-26 in F2, RP-22 in G3, RP-23 in H4, RP-24 in G5, RP-25 and shield SHD-25 in H5, IDF-2 in J1, panel LP-2C in J3 and LP-2D in J5.)

Figure 1. Read point locations, from plan A-102 Rev C. A bay takes the letter of the gridline on its left and the number of the gridline above it.

#### 3. Connection diagram

(picture: Connection diagram. SW-IDF2 ports 9, 10, 14, 15, 17 and 18 to readers RDR-21, 26, 22, 23, 24 and 25, port 12 to EDGE-02, and each reader to its antennas, photo-eyes and stack light. The same connections are tabulated in sections 4 and 5.)

#### 4. Equipment by read point

Heights are to the center of the device, above finished floor (AFF). W and E are the posts as you face north from the doors. Left and right at RP-22 are as you look downstream. Antenna cables have an RP-TNC male at the reader and an N male at the antenna. Ratings are in 4.9.

##### 4.1 Edge controller, IDF-2, Bay J1

| **ID**      | **Item, make and model**            | **Serial no.** | **Location and mounting** | **Connected to and power source**                             |
|-------------|-------------------------------------|----------------|---------------------------|---------------------------------------------------------------|
| **EDGE-02** | Edge controller, Brightwater BX-310 | BW31-204417    | IDF-2 rack, U22           | SW-IDF2 port 12, jack IDF2-D12. 120 VAC, circuit not recorded |

##### 4.2 RP-21 Tagging bench, Bay E2

| **ID**     | **Item, make and model** | **Serial no.** | **Location and mounting**                    | **Connected to and power source**                           |
|------------|--------------------------|----------------|----------------------------------------------|-------------------------------------------------------------|
| **RDR-21** | Reader, Norvane NR-210   | N2-260311      | Bracket under bench, left rear. No enclosure | SW-IDF2 port 9, jack IDF2-D09. PoE 802.3af, no other supply |

Antennas: Caldera RF CA-NF12 near field pad. Cables: made up by Redbird.

| **Port** | **Antenna** | **Serial no.** | **Position**            | **Height, in** | **Tilt, deg** | **Cable** | **Type, length** | **Route**                  |
|----------|-------------|----------------|-------------------------|----------------|---------------|-----------|------------------|----------------------------|
| **1**    | ANT-21-1    | F12-07731      | Under bench top, center | 33             | facing up     | CBL-21-1  | LMR-240, 6 ft    | Clipped to bench underside |
| **2**    | None        |                | Port capped             |                |               | None      |                  |                            |

##### 4.3 RP-22 Fold line tunnel, Bay G3

| **ID**      | **Item, make and model**                        | **Serial no.** | **Location and mounting**                        | **Connected to and power source**                            |
|-------------|-------------------------------------------------|----------------|--------------------------------------------------|--------------------------------------------------------------|
| **RDR-22**  | Reader, Norvane NR-440                          | N4-260874      | Inside ENC-22                                    | SW-IDF2 port 14, jack IDF2-D14. PoE 802.3at, no other supply |
| **ENC-22**  | Enclosure with 24 VDC supply, Stanmore N4X-1412 | Not recorded   | Tunnel frame, operator side, 50 in AFF           | Panel LP-2C ckt 11, 120 VAC. Bay J3                          |
| **PE-22-A** | Photo-eye, Halden PX-30R, with 3 in reflector   | HX-711820      | 20 in upstream of antenna plane, 4 in above belt | RDR-22 GPI 1. 24 VDC from ENC-22                             |
| **SL-22**   | Stack light, Lumatek TL-2                       | LT-97406       | Tunnel frame, operator side                      | RDR-22 GPO 1 green, GPO 2 red. 24 VDC from ENC-22            |

Antennas: Caldera RF CA-9025C circular panel. Cables: made up by Redbird.

| **Port** | **Antenna** | **Serial no.** | **Position** | **Height, in** | **Tilt, deg** | **Cable** | **Type, length** | **Route**    |
|----------|-------------|----------------|--------------|----------------|---------------|-----------|------------------|--------------|
| **1**    | ANT-22-1    | C25-41806      | Top          | 66             | facing down   | CBL-22-1  | LMR-240, 8 ft    | Tunnel frame |
| **2**    | ANT-22-2    | C25-41807      | Left         | 48             | 0             | CBL-22-2  | LMR-240, 8 ft    | Tunnel frame |
| **3**    | ANT-22-3    | C25-41809      | Right        | 48             | 0             | CBL-22-3  | LMR-240, 12 ft   | Tunnel frame |
| **4**    | ANT-22-4    | C25-41810      | Bottom       | 30             | facing up     | CBL-22-4  | LMR-240, 12 ft   | Tunnel frame |

##### 4.4 RP-23 Pack-out portal, Bay H4

| **ID**      | **Item, make and model**                        | **Serial no.** | **Location and mounting**        | **Connected to and power source**                             |
|-------------|-------------------------------------------------|----------------|----------------------------------|---------------------------------------------------------------|
| **RDR-23**  | Reader, Norvane NR-440                          | N4-260877      | Inside ENC-23                    | SW-IDF2 port 15, jack IDF2-D15. PoE 802.3at, no other supply  |
| **ENC-23**  | Enclosure with 24 VDC supply, Stanmore N4X-1412 | Not recorded   | W post, 54 in AFF                | Panel LP-2C ckt 13, 120 VAC. Bay J3                           |
| **PE-23-A** | Photo-eye, Halden PX-30R, with 3 in reflector   | HX-711823      | Plant side of posts, 24 in AFF   | RDR-23 GPI 1. 24 VDC from ENC-23                              |
| **PE-23-B** | Photo-eye, Halden PX-30R, with 3 in reflector   | HX-711824      | Staging side of posts, 24 in AFF | RDR-23 GPI 2. 24 VDC from ENC-23                              |
| **SL-23**   | Stack light with horn, Lumatek TL-2H            | LT-98120       | Top of W post                    | RDR-23 GPO 1 green, GPO 2 red, GPO 3 horn. 24 VDC from ENC-23 |

Antennas: Caldera RF CA-9025C circular panel. Cables: made up by Redbird.

| **Port** | **Antenna** | **Serial no.** | **Position** | **Height, in** | **Tilt, deg** | **Cable** | **Type, length** | **Route**                    |
|----------|-------------|----------------|--------------|----------------|---------------|-----------|------------------|------------------------------|
| **1**    | ANT-23-1    | C25-41812      | W lower      | 30             | 0             | CBL-23-1  | LMR-240, 15 ft   | In W post                    |
| **2**    | ANT-23-2    | C25-41813      | W upper      | 62             | 15 down       | CBL-23-2  | LMR-240, 15 ft   | In W post                    |
| **3**    | ANT-23-3    | C25-41815      | E lower      | 30             | 0             | CBL-23-3  | LMR-400, 30 ft   | Overhead conduit around FD-6 |
| **4**    | ANT-23-4    | C25-41816      | E upper      | 62             | 15 down       | CBL-23-4  | LMR-400, 30 ft   | Overhead conduit around FD-6 |

##### 4.5 RP-24 Dispatch Door 7, Bay G5

**The two E post antennas are landed the other way round from RP-23 and RP-25.** E upper is on port 3 and E lower is on port 4. The reader settings and all labels in this record follow the wiring.

| **ID**      | **Item, make and model**                        | **Serial no.** | **Location and mounting**      | **Connected to and power source**                             |
|-------------|-------------------------------------------------|----------------|--------------------------------|---------------------------------------------------------------|
| **RDR-24**  | Reader, Norvane NR-440                          | N4-261309      | Inside ENC-24                  | SW-IDF2 port 17, jack IDF2-D17. PoE 802.3at, no other supply  |
| **ENC-24**  | Enclosure with 24 VDC supply, Stanmore N4X-1412 | Not recorded   | W post, 54 in AFF              | Panel LP-2D ckt 4, 120 VAC. Bay J5                            |
| **PE-24-A** | Photo-eye, Halden PX-30R, with 3 in reflector   | HX-711826      | Plant side of posts, 24 in AFF | RDR-24 GPI 1. 24 VDC from ENC-24                              |
| **PE-24-B** | Photo-eye, Halden PX-30R, with 3 in reflector   | HX-711827      | Door side of posts, 24 in AFF  | RDR-24 GPI 2. 24 VDC from ENC-24                              |
| **SL-24**   | Stack light with horn, Lumatek TL-2H            | LT-98121       | Top of W post                  | RDR-24 GPO 1 green, GPO 2 red, GPO 3 horn. 24 VDC from ENC-24 |

Antennas: Caldera RF CA-9025C circular panel. Cables: made up by Redbird.

| **Port** | **Antenna** | **Serial no.** | **Position** | **Height, in** | **Tilt, deg** | **Cable** | **Type, length** | **Route**      |
|----------|-------------|----------------|--------------|----------------|---------------|-----------|------------------|----------------|
| **1**    | ANT-24-1    | C25-41819      | W lower      | 30             | 0             | CBL-24-1  | LMR-240, 15 ft   | In W post      |
| **2**    | ANT-24-2    | C25-41820      | W upper      | 66             | 15 down       | CBL-24-2  | LMR-240, 15 ft   | In W post      |
| **3**    | ANT-24-3    | C25-41822      | E upper      | 66             | 15 down       | CBL-24-3  | LMR-400, 35 ft   | Header raceway |
| **4**    | ANT-24-4    | C25-41821      | E lower      | 30             | 0             | CBL-24-4  | LMR-400, 35 ft   | Header raceway |

##### 4.6 RP-25 Dispatch Door 8, Bay H5

ANT-25-4 is tilted 30 deg down. The other upper portal antennas are at 15 deg. The tilt, the lower power settings and SHD-25 together keep this door from reading carts staged at Door 7.

| **ID**      | **Item, make and model**                                                        | **Serial no.** | **Location and mounting**         | **Connected to and power source**                             |
|-------------|---------------------------------------------------------------------------------|----------------|-----------------------------------|---------------------------------------------------------------|
| **RDR-25**  | Reader, Norvane NR-440                                                          | N4-260881      | Inside ENC-25                     | SW-IDF2 port 18, jack IDF2-D18. PoE 802.3at, no other supply  |
| **ENC-25**  | Enclosure with 24 VDC supply, Stanmore N4X-1412                                 | Not recorded   | W post, 54 in AFF                 | Panel LP-2D ckt 6, 120 VAC. Bay J5                            |
| **PE-25-A** | Photo-eye, Halden PX-30R, with 3 in reflector                                   | HX-711829      | Plant side of posts, 24 in AFF    | RDR-25 GPI 1. 24 VDC from ENC-25                              |
| **PE-25-B** | Photo-eye, Halden PX-30R, with 3 in reflector                                   | HX-711831      | Door side of posts, 24 in AFF     | RDR-25 GPI 2. 24 VDC from ENC-25                              |
| **SL-25**   | Stack light with horn, Lumatek TL-2H                                            | LT-98124       | Top of W post                     | RDR-25 GPO 1 green, GPO 2 red, GPO 3 horn. 24 VDC from ENC-25 |
| **SHD-25**  | RF shield panel, aluminum sheet, 48 x 96 in, 0.063 in thick, UHMW face. Redbird | None           | W post, on the side facing Door 7 | Bonded to building steel                                      |

Antennas: Caldera RF CA-9025C circular panel. Cables: made up by Redbird.

| **Port** | **Antenna** | **Serial no.** | **Position** | **Height, in** | **Tilt, deg** | **Cable** | **Type, length** | **Route**                          |
|----------|-------------|----------------|--------------|----------------|---------------|-----------|------------------|------------------------------------|
| **1**    | ANT-25-1    | C25-41824      | W lower      | 30             | 0             | CBL-25-1  | LMR-240, 15 ft   | In W post                          |
| **2**    | ANT-25-2    | C25-41825      | W upper      | 66             | 15 down       | CBL-25-2  | LMR-240, 15 ft   | In W post                          |
| **3**    | ANT-25-3    | C25-41827      | E lower      | 30             | 0             | CBL-25-3  | LMR-400, 40 ft   | Header raceway, over door operator |
| **4**    | ANT-25-4    | C25-41828      | E upper      | 66             | 30 down       | CBL-25-4  | LMR-400, 40 ft   | Header raceway, over door operator |

##### 4.7 RP-26 Repair bench, Bay F2

| **ID**     | **Item, make and model** | **Serial no.** | **Location and mounting**                    | **Connected to and power source**                            |
|------------|--------------------------|----------------|----------------------------------------------|--------------------------------------------------------------|
| **RDR-26** | Reader, Norvane NR-210   | N2-260318      | Bracket under bench, left rear. No enclosure | SW-IDF2 port 10, jack IDF2-D10. PoE 802.3af, no other supply |

Antennas: Caldera RF CA-NF12 near field pad. Cables: made up by Redbird.

| **Port** | **Antenna** | **Serial no.** | **Position**            | **Height, in** | **Tilt, deg** | **Cable** | **Type, length** | **Route**                  |
|----------|-------------|----------------|-------------------------|----------------|---------------|-----------|------------------|----------------------------|
| **1**    | ANT-26-1    | F12-07734      | Under bench top, center | 33             | facing up     | CBL-26-1  | LMR-240, 6 ft    | Clipped to bench underside |
| **2**    | None        |                | Port capped             |                |               | None      |                  |                            |

##### 4.8 Spare

| **ID**      | **Item, make and model**     | **Serial no.** | **Location**       | **Fits**                      |
|-------------|------------------------------|----------------|--------------------|-------------------------------|
| **SPR-001** | Antenna, Caldera RF CA-9025C | C25-41830      | Stores, shelf C-14 | Any antenna at RP-22 to RP-25 |

This is the only Phase 2 spare recorded.

##### 4.9 Part ratings and warranty

| **Part**                   | **Ratings that matter for a replacement**                                                                                                                                 | **Warranty end** |
|----------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------|
| **Norvane NR-440**         | 4 ports, RP-TNC female. PoE 802.3at, 25.5 W maximum. On 802.3af it is held to 30.0 dBm. 4 inputs and 4 outputs, 5 to 30 VDC, opto-isolated. 24 VDC terminal not used here | 2028-06-09       |
| **Norvane NR-210**         | 2 ports, RP-TNC female. PoE 802.3af, 12.9 W maximum. 10.0 to 27.0 dBm                                                                                                     | 2028-06-09       |
| **Caldera RF CA-9025C**    | 902 to 928 MHz, right hand circular, N female, 5.5 dBi maximum linear gain, 10 W maximum input, IP67                                                                      | 2027-06-09       |
| **Caldera RF CA-NF12**     | Near field, reads to about 8 in above the pad, N female, 2 W maximum input, IP65                                                                                          | 2027-06-09       |
| **Redbird antenna cables** | 50 ohm. Loss at 900 MHz: LMR-240 7.6 dB per 100 ft, LMR-400 3.9 dB per 100 ft. Minimum bend radius: LMR-240 0.75 in, LMR-400 1.00 in                                      | 2027-06-09       |
| **Halden PX-30R**          | Polarized retro-reflective, 0.3 to 16 ft, 10 to 30 VDC, PNP output, wired dark-on, IP67                                                                                   | 2029-06-09       |
| **Lumatek TL-2, TL-2H**    | 24 VDC LED, green and red. TL-2H adds an 85 dB horn                                                                                                                       | 2027-06-09       |
| **Stanmore N4X-1412**      | 14 x 12 x 8 in, NEMA 4X, 120 VAC in, 24 VDC 2.5 A supply on DIN rail                                                                                                      | 2027-06-09       |
| **Brightwater BX-310**     | 1U, 8 core, 32 GB, 2 x 480 GB SSD mirrored, 2 x 1G network, 120 VAC                                                                                                       | 2029-06-09       |
| **SHD-25 and SPR-001**     | Shield panel fabricated by Redbird. Spare CA-9025C                                                                                                                        | 2027-06-09       |

#### 5. Connections and settings

Reader settings are from the 2026-06-09 export. The log records no changes after it.

##### 5.1 Network

All readers: static address, mask 255.255.255.0, gateway 10.20.46.1, time server (NTP) 10.20.0.10, access port on VLAN 46, untagged, 1G. Hostnames are the reader ID in lower case, such as rdr-24.

| **Device**  | **IP address** | **MAC address**   | **SW-IDF2 port** | **Jack** | **PoE mode** | **PoE draw, W, 2026-06-09** |
|-------------|----------------|-------------------|------------------|----------|--------------|-----------------------------|
| **EDGE-02** | 10.20.46.10    | 3C:EC:EF:71:08:D4 | 12               | IDF2-D12 | off          | n/a                         |
| **RDR-21**  | 10.20.46.21    | 8C:3A:71:20:5E:14 | 9                | IDF2-D09 | 802.3af      | 7.4                         |
| **RDR-22**  | 10.20.46.22    | 8C:3A:71:44:0B:72 | 14               | IDF2-D14 | 802.3at      | 17.1                        |
| **RDR-23**  | 10.20.46.23    | 8C:3A:71:44:0B:75 | 15               | IDF2-D15 | 802.3at      | 19.6                        |
| **RDR-24**  | 10.20.46.24    | 8C:3A:71:44:1D:2A | 17               | IDF2-D17 | 802.3at      | 20.8                        |
| **RDR-25**  | 10.20.46.25    | 8C:3A:71:44:0B:79 | 18               | IDF2-D18 | 802.3at      | 19.2                        |
| **RDR-26**  | 10.20.46.26    | 8C:3A:71:20:5E:1B | 10               | IDF2-D10 | 802.3af      | 7.6                         |

Port 16 is free, 802.3at and on VLAN 46. It is the only free port set up for an NR-440. The uplink to SW-CORE-1 is port 24, 10G, trunk for VLANs 1, 20, 30 and 46.

##### 5.2 Inputs, outputs and triggers

An input goes high when its beam is broken. Green is GPO 1, red is GPO 2 and the horn is GPO 3.

[TABLE]

##### 5.3 Antenna power and receive threshold

| **Reader** | **Port 1, dBm** | **Port 2, dBm** | **Port 3, dBm** | **Port 4, dBm** | **Receive threshold** |
|------------|-----------------|-----------------|-----------------|-----------------|-----------------------|
| **RDR-21** | 18.0            | Off             | n/a             | n/a             | None set              |
| **RDR-22** | 24.0            | 24.0            | 24.0            | 22.5            | -72 dBm, all ports    |
| **RDR-23** | 30.0            | 30.0            | 30.0            | 30.0            | None set              |
| **RDR-24** | 31.0            | 31.0            | 31.5            | 31.5            | -72 dBm, all ports    |
| **RDR-25** | 30.0            | 30.0            | 27.0            | 27.0            | -72 dBm, all ports    |
| **RDR-26** | 20.0            | Off             | n/a             | n/a             | None set              |

RDR-23 is the only four-port reader with no receive threshold. The log gives no reason. It passed acceptance this way.

##### 5.4 Air protocol

All readers: EPC Gen2v2, region FCC_902_928, hopping over 50 channels.

| **Reader** | **Mode** | **Session** | **Target** | **Population estimate** |
|------------|----------|-------------|------------|-------------------------|
| **RDR-21** | M4_250k  | S0          | dual       | 8                       |
| **RDR-22** | M2_320k  | S1          | single_A   | 32                      |
| **RDR-23** | M4_250k  | S2          | single_A   | 400                     |
| **RDR-24** | M4_250k  | S2          | single_A   | 400                     |
| **RDR-25** | M4_250k  | S2          | single_A   | 400                     |
| **RDR-26** | M4_250k  | S0          | dual       | 4                       |

##### 5.5 Tag filter

RDR-22 to RDR-26 report only tags whose first 38 EPC bits match the Trinity Basin header, filter, partition and company prefix. RDR-21 has no filter and reports every tag it reads.

| **Action**        | **Memory bank** | **Bit pointer** | **Bit length** | **Mask, hex** |
|-------------------|-----------------|-----------------|----------------|---------------|
| report_match_only | EPC             | 32              | 38             | 33143493CC    |

Bit 32 is where the EPC starts in the EPC bank. The mask is written as 40 bits and the last 2 are ignored.

##### 5.6 Firmware and data output

All readers: MQTT over TLS to broker 10.20.46.10 (EDGE-02), port 8883, QoS 1. Every read carries epc, antenna, rssi, first_seen, last_seen and count. RDR-21 and RDR-26 also send tid.

| **Device**  | **Firmware** | **MQTT topic**            | **MQTT user** | **Repeat reads held back (dedupe)** |
|-------------|--------------|---------------------------|---------------|-------------------------------------|
| **RDR-21**  | 2.8.0        | linen/clean/rp21/reads    | rdr21         | Off (0 ms)                          |
| **RDR-22**  | 4.2.1        | linen/clean/rp22/reads    | rdr22         | 1000 ms                             |
| **RDR-23**  | 4.2.1        | linen/clean/rp23/reads    | rdr23         | 5000 ms                             |
| **RDR-24**  | 4.2.1        | linen/clean/rp24/reads    | rdr24         | 5000 ms                             |
| **RDR-25**  | 4.2.1        | linen/clean/rp25/reads    | rdr25         | 5000 ms                             |
| **RDR-26**  | 2.8.0        | linen/clean/rp26/reads    | rdr26         | Off (0 ms)                          |
| **EDGE-02** | EdgeOS 10.1  | Receives all of the above | n/a           | n/a                                 |

##### 5.7 Passwords and keys

None are in this record.

| **Password**                             | **Held by**                    |
|------------------------------------------|--------------------------------|
| Tag access password (locks the EPC bank) | Alice Castro, IT, in the vault |
| MQTT account passwords, rdr21 to rdr26   | Not recorded, see section 1    |
| NR Fleet Manager login                   | Not recorded, see section 1    |

#### 6. Radiated power

All 18 antennas in use are inside the 47 CFR 15.247 limits of 30.0 dBm at the antenna and 36.0 dBm EIRP. The tightest are ANT-24-3 and ANT-24-4, at 29.9 dBm.

| **Antenna**  | **Position**            | **Power at reader, dBm** | **Cable**      | **Cable and connector loss, dB** | **Power at antenna, dBm** | **Gain, dBi** | **EIRP, dBm** |
|--------------|-------------------------|--------------------------|----------------|----------------------------------|---------------------------|---------------|---------------|
| **ANT-21-1** | Under bench top, center | 18.0                     | LMR-240, 6 ft  | 0.7                              | 17.3                      | -8.0          | 9.3           |
| **ANT-22-1** | Top                     | 24.0                     | LMR-240, 8 ft  | 0.8                              | 23.2                      | 5.5           | 28.7          |
| **ANT-22-2** | Left                    | 24.0                     | LMR-240, 8 ft  | 0.8                              | 23.2                      | 5.5           | 28.7          |
| **ANT-22-3** | Right                   | 24.0                     | LMR-240, 12 ft | 1.1                              | 22.9                      | 5.5           | 28.4          |
| **ANT-22-4** | Bottom                  | 22.5                     | LMR-240, 12 ft | 1.1                              | 21.4                      | 5.5           | 26.9          |
| **ANT-23-1** | W lower                 | 30.0                     | LMR-240, 15 ft | 1.3                              | 28.7                      | 5.5           | 34.2          |
| **ANT-23-2** | W upper                 | 30.0                     | LMR-240, 15 ft | 1.3                              | 28.7                      | 5.5           | 34.2          |
| **ANT-23-3** | E lower                 | 30.0                     | LMR-400, 30 ft | 1.4                              | 28.6                      | 5.5           | 34.1          |
| **ANT-23-4** | E upper                 | 30.0                     | LMR-400, 30 ft | 1.4                              | 28.6                      | 5.5           | 34.1          |
| **ANT-24-1** | W lower                 | 31.0                     | LMR-240, 15 ft | 1.3                              | 29.7                      | 5.5           | 35.2          |
| **ANT-24-2** | W upper                 | 31.0                     | LMR-240, 15 ft | 1.3                              | 29.7                      | 5.5           | 35.2          |
| **ANT-24-3** | E upper                 | 31.5                     | LMR-400, 35 ft | 1.6                              | 29.9                      | 5.5           | 35.4          |
| **ANT-24-4** | E lower                 | 31.5                     | LMR-400, 35 ft | 1.6                              | 29.9                      | 5.5           | 35.4          |
| **ANT-25-1** | W lower                 | 30.0                     | LMR-240, 15 ft | 1.3                              | 28.7                      | 5.5           | 34.2          |
| **ANT-25-2** | W upper                 | 30.0                     | LMR-240, 15 ft | 1.3                              | 28.7                      | 5.5           | 34.2          |
| **ANT-25-3** | E lower                 | 27.0                     | LMR-400, 40 ft | 1.8                              | 25.2                      | 5.5           | 30.7          |
| **ANT-25-4** | E upper                 | 27.0                     | LMR-400, 40 ft | 1.8                              | 25.2                      | 5.5           | 30.7          |
| **ANT-26-1** | Under bench top, center | 20.0                     | LMR-240, 6 ft  | 0.7                              | 19.3                      | -8.0          | 11.3          |

- Loss is the 900 MHz figure (LMR-240 7.6 dB, LMR-400 3.9 dB per 100 ft) times the length, plus 0.2 dB for the two connectors. Power at the antenna is power at the reader less loss. EIRP adds the maximum linear gain. The results are rounded only at the end.

- **Cables at RP-24 set the legal power.** RDR-24 runs above 30.0 dBm at all four ports and relies on cable loss to stay inside the limit. At these settings, anything shorter than about 34 ft of LMR-400 on ports 3 and 4, or about 11 ft of LMR-240 on ports 1 and 2, puts the antenna over 30.0 dBm. A change of cable type has the same effect. The maker requires professional installation for settings above 30.0 dBm.

- RDR-24 also needs an 802.3at switch port. On 802.3af the NR-440 cannot go above 30.0 dBm.

#### 7. Tag data

The tag is the LT-70 textile laundry tag, 2.76 x 0.59 in, heat-sealed in the hem corner and rated for 200 wash cycles and a 60 bar press. It is EPC Gen2v2 with a 96-bit EPC and a 96-bit TID that holds a 48-bit serial. The EPC bank is locked with the plant access password after writing, but not permalocked. The linen system issues the serial numbers.

##### Field layout, with sample S-1 worked through

The EPC is encoded as GRAI-96. Sample S-1 is a flat sheet from the acceptance load. It read as **33143493CC09C6800000BC55**.

Each hex digit is four bits. Split the 96 bits as shown, then turn each piece into a decimal number.

| **Field**          | **Bits**           | **Binary in S-1**                               | **Decimal** | **Meaning**                                |
|--------------------|--------------------|-------------------------------------------------|-------------|--------------------------------------------|
| **Header**         | 0 to 7 (8 bits)    | 0011 0011                                       | 51 (hex 33) | GRAI-96                                    |
| **Filter value**   | 8 to 10 (3 bits)   | 000                                             | 0           | As encoded on all tags                     |
| **Partition**      | 11 to 13 (3 bits)  | 101                                             | 5           | 7-digit company prefix, 5-digit asset type |
| **Company prefix** | 14 to 37 (24 bits) | 0000 1101 0010 0100 1111 0011                   | 861427      | 0861427, Trinity Basin. Pad to 7 digits    |
| **Asset type**     | 38 to 57 (20 bits) | 0000 0010 0111 0001 1010                        | 10010       | Sheet, flat                                |
| **Serial number**  | 58 to 95 (38 bits) | 0000 0000 0000 0000 0000 0010 1111 0001 0101 01 | 48213       | This item                                  |

S-1 is asset type 10010, serial 48213. As a tag URI it is urn:epc:tag:grai-96:0.0861427.10010.48213. The first 38 bits are what the filter in 5.5 checks.

##### Other acceptance samples

| **Sample** | **EPC, hex**             | **Asset type** | **Item**                | **Serial number** |
|------------|--------------------------|----------------|-------------------------|-------------------|
| **S-2**    | 33143493CC13A3800001FD99 | 20110          | Patient gown            | 130457            |
| **S-3**    | 33143493CC1D4E8000001E16 | 30010          | Surgical gown, reusable | 7702              |

##### Asset types

| **Asset type** | **Item**           | **Asset type** | **Item**                |
|----------------|--------------------|----------------|-------------------------|
| **10010**      | Sheet, flat        | **20020**      | Scrub pant              |
| **10020**      | Sheet, fitted knit | **20110**      | Patient gown            |
| **10210**      | Blanket, thermal   | **30010**      | Surgical gown, reusable |
| **10220**      | Blanket, bath      | **30110**      | OR wrap and drape       |
| **20010**      | Scrub top          |                |                         |

#### 8. Baseline performance

Results of the acceptance run on 2026-06-09. The contract figure is 99.5 percent of tags read at each read point with no strays. All six passed.

| **Read point** | **Load**                                                     | **Tags present** | **Tags read** | **Missed** | **Read rate, %** | **Strays** |
|----------------|--------------------------------------------------------------|------------------|---------------|------------|------------------|------------|
| **RP-21**      | 200 new tags, written then read back                         | 200              | 200           | 0          | 100.00           | 0          |
| **RP-22**      | 300 folded bundles of 10 at 60 ft/min                        | 3,000            | 2,997         | 3          | 99.90            | 0          |
| **RP-23**      | 20 loaded carts, walked through                              | 7,640            | 7,625         | 15         | 99.80            | 0          |
| **RP-24**      | Same 20 carts, 10 out and 10 in                              | 7,640            | 7,619         | 21         | 99.73            | 0          |
| **RP-25**      | Same 20 carts, 10 out and 10 in, four carts staged at Door 7 | 7,640            | 7,612         | 28         | 99.63            | 0          |
| **RP-26**      | 100 single pieces laid on bench                              | 100              | 100           | 0          | 100.00           | 0          |


… (the rest is in the original file)

## RFID\_equipment\_register.xlsx

[Open the file](output/RFID_equipment_register.xlsx) · Excel workbook, 15 KB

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
| EDGE-02 | Edge controller | RP-21, RP-22, RP-23, RP-24, RP-25, RP-26 | Brightwater | BX-310 | BW31-204417 | Bay J1, IDF-2 | Rack, U22 | SW-IDF2 | 12 | 10.20.46.10 | 3C:EC:EF:71:08:D4 | EdgeOS 10.1 | 2026-05-18 | 2029-06-09 | In service |
| RDR-21 | Reader, 2-port | RP-21 | Norvane | NR-210 | N2-260311 | Bay E2, tagging bench | Bracket under bench, left rear | SW-IDF2 | 9 | 10.20.46.21 | 8C:3A:71:20:5E:14 | 2.8.0 | 2026-05-18 | 2028-06-09 | In service |
| ANT-21-1 | Antenna, near field pad | RP-21 | Caldera RF | CA-NF12 | F12-07731 | Bay E2, tagging bench | Under bench top, center | RDR-21 | 1 |   |   |   | 2026-05-18 | 2027-06-09 | In service |
| CBL-21-1 | Antenna cable | RP-21 | Redbird | LMR-240, 6 ft |   | Bay E2, tagging bench | Clipped to bench underside | RDR-21 to ANT-21-1 | 1 |   |   |   | 2026-05-18 | 2027-06-09 | In service |
| RDR-22 | Reader, 4-port | RP-22 | Norvane | NR-440 | N4-260874 | Bay G3, fold line 2 tunnel | In ENC-22 | SW-IDF2 | 14 | 10.20.46.22 | 8C:3A:71:44:0B:72 | 4.2.1 | 2026-05-19 | 2028-06-09 | In service |
| ENC-22 | Enclosure with 24 VDC supply | RP-22 | Stanmore | N4X-1412 |   | Bay G3, fold line 2 tunnel | Tunnel frame, operator side, 50 in AFF | LP-2C | ckt 11 |   |   |   | 2026-05-19 | 2027-06-09 | In service |
| ANT-22-1 | Antenna, circular panel | RP-22 | Caldera RF | CA-9025C | C25-41806 | Bay G3, fold line 2 tunnel | Top | RDR-22 | 1 |   |   |   | 2026-05-19 | 2027-06-09 | In service |
| ANT-22-2 | Antenna, circular panel | RP-22 | Caldera RF | CA-9025C | C25-41807 | Bay G3, fold line 2 tunnel | Left | RDR-22 | 2 |   |   |   | 2026-05-19 | 2027-06-09 | In service |
| ANT-22-3 | Antenna, circular panel | RP-22 | Caldera RF | CA-9025C | C25-41809 | Bay G3, fold line 2 tunnel | Right | RDR-22 | 3 |   |   |   | 2026-05-19 | 2027-06-09 | In service |
| ANT-22-4 | Antenna, circular panel | RP-22 | Caldera RF | CA-9025C | C25-41810 | Bay G3, fold line 2 tunnel | Bottom | RDR-22 | 4 |   |   |   | 2026-05-19 | 2027-06-09 | In service |
| CBL-22-1 | Antenna cable | RP-22 | Redbird | LMR-240, 8 ft |   | Bay G3, fold line 2 tunnel | Tunnel frame | RDR-22 to ANT-22-1 | 1 |   |   |   | 2026-05-19 | 2027-06-09 | In service |
| CBL-22-2 | Antenna cable | RP-22 | Redbird | LMR-240, 8 ft |   | Bay G3, fold line 2 tunnel | Tunnel frame | RDR-22 to ANT-22-2 | 2 |   |   |   | 2026-05-19 | 2027-06-09 | In service |
| CBL-22-3 | Antenna cable | RP-22 | Redbird | LMR-240, 12 ft |   | Bay G3, fold line 2 tunnel | Tunnel frame | RDR-22 to ANT-22-3 | 3 |   |   |   | 2026-05-19 | 2027-06-09 | In service |
| CBL-22-4 | Antenna cable | RP-22 | Redbird | LMR-240, 12 ft |   | Bay G3, fold line 2 tunnel | Tunnel frame | RDR-22 to ANT-22-4 | 4 |   |   |   | 2026-05-19 | 2027-06-09 | In service |
| PE-22-A | Photo-eye | RP-22 | Halden | PX-30R | HX-711820 | Bay G3, fold line 2 tunnel | 20 in upstream of antenna plane, 4 in above belt | RDR-22 | GPI 1 |   |   |   | 2026-05-19 | 2029-06-09 | In service |
| SL-22 | Stack light, 2 color | RP-22 | Lumatek | TL-2 | LT-97406 | Bay G3, fold line 2 tunnel | Tunnel frame, operator side | RDR-22 | GPO 1-2 |   |   |   | 2026-05-19 | 2027-06-09 | In service |
| RDR-23 | Reader, 4-port | RP-23 | Norvane | NR-440 | N4-260877 | Bay H4, pack-out portal | In ENC-23 | SW-IDF2 | 15 | 10.20.46.23 | 8C:3A:71:44:0B:75 | 4.2.1 | 2026-05-20 | 2028-06-09 | In service |
| ENC-23 | Enclosure with 24 VDC supply | RP-23 | Stanmore | N4X-1412 |   | Bay H4, pack-out portal | W post, 54 in AFF | LP-2C | ckt 13 |   |   |   | 2026-05-20 | 2027-06-09 | In service |
| ANT-23-1 | Antenna, circular panel | RP-23 | Caldera RF | CA-9025C | C25-41812 | Bay H4, pack-out portal | W lower | RDR-23 | 1 |   |   |   | 2026-05-20 | 2027-06-09 | In service |
| ANT-23-2 | Antenna, circular panel | RP-23 | Caldera RF | CA-9025C | C25-41813 | Bay H4, pack-out portal | W upper | RDR-23 | 2 |   |   |   | 2026-05-20 | 2027-06-09 | In service |
| ANT-23-3 | Antenna, circular panel | RP-23 | Caldera RF | CA-9025C | C25-41815 | Bay H4, pack-out portal | E lower | RDR-23 | 3 |   |   |   | 2026-05-20 | 2027-06-09 | In service |
| ANT-23-4 | Antenna, circular panel | RP-23 | Caldera RF | CA-9025C | C25-41816 | Bay H4, pack-out portal | E upper | RDR-23 | 4 |   |   |   | 2026-05-20 | 2027-06-09 | In service |
| CBL-23-1 | Antenna cable | RP-23 | Redbird | LMR-240, 15 ft |   | Bay H4, pack-out portal | In W post | RDR-23 to ANT-23-1 | 1 |   |   |   | 2026-05-20 | 2027-06-09 | In service |
| CBL-23-2 | Antenna cable | RP-23 | Redbird | LMR-240, 15 ft |   | Bay H4, pack-out portal | In W post | RDR-23 to ANT-23-2 | 2 |   |   |   | 2026-05-20 | 2027-06-09 | In service |
| CBL-23-3 | Antenna cable | RP-23 | Redbird | LMR-400, 30 ft |   | Bay H4, pack-out portal | Overhead conduit around FD-6 | RDR-23 to ANT-23-3 | 3 |   |   |   | 2026-05-20 | 2027-06-09 | In service |
| CBL-23-4 | Antenna cable | RP-23 | Redbird | LMR-400, 30 ft |   | Bay H4, pack-out portal | Overhead conduit around FD-6 | RDR-23 to ANT-23-4 | 4 |   |   |   | 2026-05-20 | 2027-06-09 | In service |
| PE-23-A | Photo-eye | RP-23 | Halden | PX-30R | HX-711823 | Bay H4, pack-out portal | Plant side of posts, 24 in AFF | RDR-23 | GPI 1 |   |   |   | 2026-05-20 | 2029-06-09 | In service |
| PE-23-B | Photo-eye | RP-23 | Halden | PX-30R | HX-711824 | Bay H4, pack-out portal | Staging side of posts, 24 in AFF | RDR-23 | GPI 2 |   |   |   | 2026-05-20 | 2029-06-09 | In service |
| SL-23 | Stack light, 2 color with horn | RP-23 | Lumatek | TL-2H | LT-98120 | Bay H4, pack-out portal | Top of W post | RDR-23 | GPO 1-3 |   |   |   | 2026-05-20 | 2027-06-09 | In service |
| RDR-24 | Reader, 4-port | RP-24 | Norvane | NR-440 | N4-261309 | Bay G5, dispatch Door 7 | In ENC-24 | SW-IDF2 | 17 | 10.20.46.24 | 8C:3A:71:44:1D:2A | 4.2.1 | 2026-05-28 | 2028-06-09 | In service |
| ENC-24 | Enclosure with 24 VDC supply | RP-24 | Stanmore | N4X-1412 |   | Bay G5, dispatch Door 7 | W post, 54 in AFF | LP-2D | ckt 4 |   |   |   | 2026-05-21 | 2027-06-09 | In service |
| ANT-24-1 | Antenna, circular panel | RP-24 | Caldera RF | CA-9025C | C25-41819 | Bay G5, dispatch Door 7 | W lower | RDR-24 | 1 |   |   |   | 2026-05-21 | 2027-06-09 | In service |

… (28 more rows and more columns in the original file)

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
- Last change: 2026-06-22, L. Cruz, Phase 2 rows added from RFID-AB-002. Phase 2 accepted 2026-06-09.
