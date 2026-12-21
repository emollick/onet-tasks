# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ACP-1\_doors\_2026-05-14.csv

[Open the file](inputs/ACP-1_doors_2026-05-14.csv) · CSV table, 1 KB

| Port | DoorName | ReaderModel | CredentialFormat | UnlockSec | HeldOpenSec | REX | DPS | LockOutput | UnlockSchedule | AccessGroups | LastModified |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | D-01 FRONT ENTRY, STOREFRONT PAIR | iCLASS SE R10 | iCLASS SE | 5 | 30 | Enabled | Enabled | Relay 1 | M-F 08:00-17:00 | All Staff | 2024-11-19 09:05 |
| 2 | D-02 LOBBY TO CUSTOMER SERVICE | iCLASS SE R40 | iCLASS SE | 5 | 30 | Enabled | Enabled | Relay 2 | None | All Staff | 2024-11-19 09:05 |
| 3 | D-03 EMPLOYEE ENTRANCE | iCLASS SE R40 | iCLASS SE | 5 | 30 | Enabled | Enabled | Relay 3 | None | All Staff | 2024-11-19 09:05 |
| 4 | D-04 CORRIDOR TO WAREHOUSE | iCLASS SE R40 | iCLASS SE | 5 | 30 | Enabled | Enabled | Relay 4 | None | All Staff | 2024-11-19 09:05 |
| 5 | D-05 IT / SECURITY CLOSET | iCLASS SE R40 | iCLASS SE | 5 | 20 | Enabled | Enabled | Relay 5 | None | IT; Management | 2024-11-19 09:05 |
| 6 | D-07 CONTROLLED DRUG CAGE | iCLASS SE R40 | iCLASS SE | 5 | 15 | Enabled | Enabled | Relay 6 | None | Cage Authorized | 2024-11-19 09:05 |
| 7 | D-06 DOCK MAN DOOR | Signo 20 | iCLASS SE / Seos | 5 | 30 | Enabled | Enabled | Relay 7 | None | Warehouse; Management | 2026-05-06 15:42 |
| 8 | D-08 COMPLIANCE / RECORDS | Signo 20 | iCLASS SE / Seos | 5 | 20 | Enabled | Enabled | Relay 8 | None | Compliance; Management | 2026-05-07 14:10 |

## IDS-1\_zone\_report\_2026-05-08.txt

[Open the file](inputs/IDS-1_zone_report_2026-05-08.txt) · text, 3 KB

```
COMPASS DOWNLOADER                                   PROGRAM UPLOAD / ZONE REPORT
====================================================================================
ACCOUNT   : CCVS-4125    CALIENTE CREEK VETERINARY SUPPLY INC
PANEL     : VISTA-32FBPT   (IDS-1)
UPLOADED  : 05/08/2026 13:26      OPERATOR: CBAILEY      REF: POS-26-0417
PARTITIONS: 1 = BUILDING    2 = CAGE

ZONE  TYPE  TYPE DESCRIPTION       PART  ALPHA DESCRIPTOR                LAST CHANGED
------------------------------------------------------------------------------------
001   01    ENTRY/EXIT #1          1     FRONT ENTRY DOOR                08/12/2021
002   01    ENTRY/EXIT #1          1     EMPLOYEE ENTRANCE DOOR          08/12/2021
003   04    INTERIOR FOLLOWER      1     CORRIDOR WAREHOUSE DOOR         08/12/2021
004   03    PERIMETER              1     IT CLOSET DOOR                  08/12/2021
005   01    ENTRY/EXIT #1          1     DOCK MAN DOOR D06               05/06/2026
006   01    ENTRY/EXIT #1          2     CAGE DOOR                       08/12/2021
007   03    PERIMETER              1     COOLER DOOR                     03/07/2023
008   03    PERIMETER              1     RETURNS DOOR                    08/12/2021
009   03    PERIMETER              1     SOUTH EMERGENCY EXIT            08/12/2021
010   03    PERIMETER              1     NORTH EMERGENCY EXIT            08/12/2021
011   03    PERIMETER              1     OVERHEAD DOOR 1                 08/12/2021
012   03    PERIMETER              1     OVERHEAD DOOR 2                 08/12/2021
013   03    PERIMETER              1     OVERHEAD DOOR 3                 08/12/2021
014   04    INTERIOR FOLLOWER      1     LOBBY MOTION                    08/12/2021
015   04    INTERIOR FOLLOWER      1     CORRIDOR MOTION                 08/12/2021
016   04    INTERIOR FOLLOWER      1     WAREHOUSE WEST MOTION           08/12/2021
017   04    INTERIOR FOLLOWER      1     WAREHOUSE EAST MOTION           08/12/2021
018   04    INTERIOR FOLLOWER      2     CAGE MOTION                     08/12/2021
019   03    PERIMETER              1     LOBBY GLASS BREAK               08/12/2021
020   06    24 HOUR SILENT         1     CUST SERVICE HOLDUP             08/12/2021
021   03    PERIMETER              1     RECORDS ROOM DOOR D08           05/07/2026
022   04    INTERIOR FOLLOWER      1     RETURNS MOTION                  05/07/2026
023   03    PERIMETER              1     CUST SERVICE GLASS BREAK        05/04/2026
024   06    24 HOUR SILENT         1     WILL CALL HOLDUP                05/04/2026
025   00    NOT USED
026   00    NOT USED
027   00    NOT USED
028   00    NOT USED
029   00    NOT USED
030   00    NOT USED
031   00    NOT USED
032   00    NOT USED
------------------------------------------------------------------------------------
ZONES IN USE: 24    NOT USED: 8

KEYPADS
ADDR  MODEL   PART  LOCATION
16    6160    1     EMPLOYEE ENTRANCE
17    6160    2     CAGE DOOR
18    6160    1     DOCK MAN DOOR

BELL OUTPUT 1: INTERIOR SIREN   PARTITIONS 1,2   TIMEOUT 10 MIN
END OF REPORT
```

## NVR-1\_cameras\_2026-05-14.csv

[Open the file](inputs/NVR-1_cameras_2026-05-14.csv) · CSV table, 2 KB

| Channel | CameraName | IPAddress | MAC | Model | SerialNo | Resolution | FPS | Codec | RecordMode | Status | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | C-01 FRONT ENTRY | 10.20.40.101 | 00:09:18:5A:21:07 | XNV-6080R | ZKDR70GM500114 | 1920x1080 | 15 | H.265 | Continuous | Online |   |
| 2 | C-02 WILL CALL | 10.20.40.102 | 00:09:18:5A:21:0C | XNV-6080R | ZKDR70GM500121 | 1920x1080 | 15 | H.265 | Continuous | Online |   |
| 3 | C-03 CUST SVC | 10.20.40.103 | 00:09:18:5A:21:13 | XNV-6080R | ZKDR70GM500126 | 1920x1080 | 15 | H.265 | Continuous | Online |   |
| 4 | C-04 CORRIDOR | 10.20.40.104 | 00:09:18:5A:21:1E | XNV-6080R | ZKDR70GM500133 | 1920x1080 | 15 | H.265 | Continuous | Online |   |
| 5 | C-05 EMP ENT N LOT | 10.20.40.105 | 00:09:18:5A:21:22 | XNV-6080R | ZKDR70GM500135 | 1920x1080 | 15 | H.265 | Continuous | Online |   |
| 6 | C-06 CAGE INT | 10.20.40.106 | 00:09:18:5A:21:2F | XNV-6080R | ZKDR70GM500140 | 1920x1080 | 15 | H.265 | Continuous | Online |   |
| 7 | C-07 CAGE DOOR D07 | 10.20.40.107 | 00:09:18:5A:21:34 | XNV-6080R | ZKDR70GM500142 | 1920x1080 | 15 | H.265 | Continuous | Online |   |
| 8 | C-08 WHSE W | 10.20.40.108 | 00:09:18:5A:21:3B | XNV-6080R | ZKDR70GM500149 | 1920x1080 | 15 | H.265 | Continuous | Online |   |
| 9 | C-09 WHSE E | 10.20.40.109 | 00:09:18:8C:40:1A | XNV-8080R | ZPW170GX300822 | 2560x1920 | 15 | H.265 | Continuous | Online |   |
| 10 | C-13 DOCK OH1-OH2 | 10.20.40.113 | 00:09:18:8C:40:27 | XNV-8080R | ZPW170GX300829 | 2560x1920 | 15 | H.265 | Continuous | Online |   |
| 11 | C-11 E YARD | 10.20.40.111 | 00:09:18:5A:21:4D | XNV-6080R | ZKDR70GM500160 | 1920x1080 | 15 | H.265 | Continuous | Online |   |
| 12 | C-12 COOLER DR | 10.20.40.112 | 00:09:18:6E:03:91 | XNV-6080R | ZNA370GR200417 | 1920x1080 | 15 | H.265 | Continuous | Online |   |
| 13 | C-14 DOCK OH2-OH3 | 10.20.40.114 | 00:09:18:8C:40:2B | XNV-8080R | ZPW170GX300831 | 2560x1920 | 15 | H.265 | Continuous | Online |   |
| 14 | C-15 RETURNS | 10.20.40.115 | 00:09:18:8C:40:33 | XNV-8080R | ZPW170GX300836 | 2560x1920 | 15 | H.265 | Continuous | Online |   |
| 15 |   |   |   |   |   |   |   |   |   | Unassigned |   |
| 16 |   |   |   |   |   |   |   |   |   | Unassigned |   |
| -- | C-10 DOCK | 10.20.40.110 | 00:09:18:5A:21:46 | XNV-6080R | ZKDR70GM500158 | 1920x1080 | 15 | H.265 | None | Archive only | Detached 2026-05-06. Footage held to 2026-08-04 |

## SEC-STD-02\_Drawing\_and\_Record\_Standard.docx

[Open the file](inputs/SEC-STD-02_Drawing_and_Record_Standard.docx) · Word document, 38 KB

#### Security Drawing and Record Standard

SEC-STD-02 Rev 1 Effective 11/14/2022 Caliente Creek Veterinary Supply, Inc.  
Owner: Brandon Hanson, Security and Compliance Approved: Kathleen Mendoza

##### 1. The record set

The record set shows what is installed today. It has two parts, always issued together at the same revision letter:

| Document                         | Files                                                                                    |
|----------------------------------|------------------------------------------------------------------------------------------|
| SY-101 Security Device Plan      | SY-101_Rev#.dxf and a full-size PDF plot, SY-101_Rev#.pdf (ARCH D, 3/16" = 1'-0", color) |
| SY-101S Security Device Schedule | SY-101S_Device_Schedule_Rev#.xlsx                                                        |

##### 2. Drawing setup

- Draw in model space, 1 unit = 1 inch. Grid A/1 is at 0,0. The border is in model space at 64x.

- Use the blocks already in the file. The tag is the TAG attribute on the device block. Do not explode blocks.

- Do not change the A- layers unless the building changed.

| Layer            | Use                                                     |
|------------------|---------------------------------------------------------|
| SY-CCTV          | Cameras                                                 |
| SY-ACCS          | Readers, electric locks, request-to-exit                |
| SY-INTR          | Contacts, motion, glass-break, hold-up, keypads, sirens |
| SY-HEAD          | Panels and rack                                         |
| SY-ANNO, SY-TABL | Notes, legend, count and revision tables                |
| SY-REVS          | Revision clouds and deltas                              |
| G-TTLB           | Border and title block                                  |

##### 3. Symbols and tags

- Ceiling and wall devices go at the installed position. Door hardware goes beside its door, on the side of the wall where it is mounted.

- Rotate camera and motion blocks to the aim direction.

- Readers, locks, request-to-exit and contacts carry the door number. Other devices take the next number in their series. Camera tags do not follow NVR channels.

- A retired tag is never used again. A device that moves, or is swapped for a newer model in the same spot, keeps its tag.

- Show installed devices only. Planned work stays off the record set.

##### 4. Revising the drawing

- Take the next revision letter. Remove clouds and deltas from the earlier revision.

- Cloud each device added, moved or removed, with a delta for the new letter. Cloud a moved device at its new position only. Model swaps and program changes go in the schedule and are not clouded. Tables and notes are not clouded.

- Bring the count table and the general notes up to date.

- Add a line to the revision table, starting "AS-BUILT PER WO" and the work order number. Keep the earlier lines.

- In the title block, fill in Drawn, Date and Rev. Leave Checked and Approved blank. They are initialed by hand on the plot.

##### 5. Revising the schedule

- Keep the existing tabs and columns.

- Put the new letter in the Rev column of every row that changed. Leave the letter alone on rows that did not.

- Install Date is the date the device now in place was installed or last moved. For a door, it is the date its access hardware was last added to.

- For moved devices, put the move date and work order in Remarks.

- Take removed devices off their tab and list them on Retired.

- Head-End shows points used against capacity. The Counts tab must match the count table on SY-101.

- Update the revision and issue date under each tab title, in the footers and on Index.

## SY-101S\_Device\_Schedule\_RevB.xlsx

[Open the file](inputs/SY-101S_Device_Schedule_RevB.xlsx) · Excel workbook, 23 KB

**Sheet: Index**

| SECURITY DEVICE SCHEDULE |   |   |   |   |   |
|---|---|---|---|---|---|
| SY-101S Rev B   Issued 03/14/2023   Caliente Creek Veterinary Supply, Inc. |   |   |   |   |   |
| Rev | Date | Description | By | Checked | Approved |
| A | 2021-08-19 | Initial record schedule | BH | KM | MJ |
| B | 2023-03-14 | As-built per WO POS-23-0206: add C-12 and DC-09, retire TS-01 | BH | KM | MJ |
| Companion drawing: SY-101, Security Device Plan, Level 1. Both are issued at the same revision. |   |   |   |   |   |
| Site: 4125 Standard Yard Road, Bakersfield, CA 93308 |   |   |   |   |   |

**Sheet: Cameras**

| CAMERAS |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SY-101S Rev B   Issued 03/14/2023   Caliente Creek Veterinary Supply, Inc. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | View | Room | Int / Ext | Model | Res | Mount | Mount Ht AFF | IP | MAC | Serial | NVR Ch | Switch Port | Cable ID | Install Date | Rev |
| C-01 | Front entry and walk | EXT S | Exterior | Hanwha XNV-6080R | 2 MP | Wall | 10'-0" | 10.20.40.101 | 00:09:18:5A:21:07 | ZKDR70GM500114 | 1 | 1 | V-01 | 2021-08-12 | A |
| C-02 | Will-call counter | 101 | Interior | Hanwha XNV-6080R | 2 MP | Ceiling | 9'-0" | 10.20.40.102 | 00:09:18:5A:21:0C | ZKDR70GM500121 | 2 | 2 | V-02 | 2021-08-12 | A |
| C-03 | Customer service floor | 102 | Interior | Hanwha XNV-6080R | 2 MP | Ceiling | 9'-0" | 10.20.40.103 | 00:09:18:5A:21:13 | ZKDR70GM500126 | 3 | 3 | V-03 | 2021-08-12 | A |
| C-04 | Corridor, looking N to D-03 | 105 | Interior | Hanwha XNV-6080R | 2 MP | Ceiling | 9'-0" | 10.20.40.104 | 00:09:18:5A:21:1E | ZKDR70GM500133 | 4 | 4 | V-04 | 2021-08-12 | A |
| C-05 | Employee entrance and N lot | EXT N | Exterior | Hanwha XNV-6080R | 2 MP | Wall | 11'-0" | 10.20.40.105 | 00:09:18:5A:21:22 | ZKDR70GM500135 | 5 | 5 | V-05 | 2021-08-12 | A |
| C-06 | Cage interior | 121 | Interior | Hanwha XNV-6080R | 2 MP | Cage frame | 9'-6" | 10.20.40.106 | 00:09:18:5A:21:2F | ZKDR70GM500140 | 6 | 6 | V-06 | 2021-08-12 | A |
| C-07 | Cage door D-07 | 120 | Interior | Hanwha XNV-6080R | 2 MP | Column 4/C | 12'-0" | 10.20.40.107 | 00:09:18:5A:21:34 | ZKDR70GM500142 | 7 | 7 | V-07 | 2021-08-12 | A |
| C-08 | Warehouse W aisle | 120 | Interior | Hanwha XNV-6080R | 2 MP | Wall | 14'-0" | 10.20.40.108 | 00:09:18:5A:21:3B | ZKDR70GM500149 | 8 | 8 | V-08 | 2021-08-12 | A |
| C-09 | Warehouse E / dock apron | 120 | Interior | Hanwha XNV-6080R | 2 MP | Wall | 14'-0" | 10.20.40.109 | 00:09:18:5A:21:40 | ZKDR70GM500151 | 9 | 9 | V-09 | 2021-08-12 | A |
| C-10 | Dock doors OH-1 to OH-3 | 120 | Interior | Hanwha XNV-6080R | 2 MP | Column 5/D | 14'-0" | 10.20.40.110 | 00:09:18:5A:21:46 | ZKDR70GM500158 | 10 | 10 | V-10 | 2021-08-12 | A |
| C-11 | East yard and dock approach | EXT E | Exterior | Hanwha XNV-6080R | 2 MP | Wall | 14'-0" | 10.20.40.111 | 00:09:18:5A:21:4D | ZKDR70GM500160 | 11 | 11 | V-11 | 2021-08-12 | A |
| C-12 | Cooler door D-09 | 120 | Interior | Hanwha XNV-6080R | 2 MP | Pendant | 12'-0" | 10.20.40.112 | 00:09:18:6E:03:91 | ZNA370GR200417 | 12 | 12 | V-12 | 2023-03-07 | B |

… (more columns in the original file)

**Sheet: Doors**

| DOORS AND ACCESS CONTROL |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SY-101S Rev B   Issued 03/14/2023   Caliente Creek Veterinary Supply, Inc. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Door | Description | From | To | Control | Reader | Reader Model | ACP-1 Port | Lock | Lock Model | Fail Mode | REX | Contact | IDS Zone | Held Open (sec) | Schedule |
| D-01 | Front entry, storefront pair | EXT S | 101 | Card | CR-01 | HID iCLASS SE R10 | 1 | EL-01 | Adams Rite 7400 strike | Fail secure | RX-01 | DC-01 | 001 | 30 | Unlocked M-F 0800-1700 |
| D-02 | Lobby to Customer Service | 101 | 102 | Card | CR-02 | HID iCLASS SE R40 | 2 | EL-02 | HES 5200 strike | Fail secure | RX-02 | DC-02 | none | 30 | Locked 24/7 |
| D-03 | Employee entrance | EXT N | 105 | Card | CR-03 | HID iCLASS SE R40 | 3 | EL-03 | HES 9600 rim strike | Fail secure | RX-03 | DC-03 | 002 | 30 | Locked 24/7 |
| D-04 | Corridor to Warehouse | 105 | 120 | Card | CR-04 | HID iCLASS SE R40 | 4 | EL-04 | HES 5200 strike | Fail secure | RX-04 | DC-04 | 003 | 30 | Locked 24/7 |
| D-05 | IT / Security Closet | 105 | 109 | Card | CR-05 | HID iCLASS SE R40 | 5 | EL-05 | HES 5200 strike | Fail secure | RX-05 | DC-05 | 004 | 20 | Locked 24/7 |
| D-06 | Dock man door | EXT E | 120 | Keyed (key set B1) |   |   |   |   |   |   | RX-06 | DC-06 | 005 |   |   |
| D-07 | Controlled drug cage | 120 | 121 | Card | CR-07 | HID iCLASS SE R40 | 6 | EL-07 | HES 9600 rim strike | Fail secure | RX-07 | DC-07 | 006 | 15 | Locked 24/7 |
| D-08 | Compliance / Records | 105 | 110 | Keyed (key set C2) |   |   |   |   |   |   |   |   | none |   |   |
| D-09 | Cooler, sliding | 120 | 122 | Latch only |   |   |   |   |   |   |   | DC-09 | 007 |   |   |
| D-10 | Returns / Quarantine | 120 | 123 | Keyed (key set C2) |   |   |   |   |   |   |   | DC-10 | 008 |   |   |
| D-11 | South emergency exit | 120 | EXT S | Exit only |   |   |   |   |   |   |   | DC-11 | 009 |   |   |
| D-12 | North emergency exit | 120 | EXT N | Exit only |   |   |   |   |   |   |   | DC-12 | 010 |   |   |
| OH-1 | Overhead dock door 1 | EXT E | 120 | Interior slide bolt |   |   |   |   |   |   |   | DC-21 | 011 |   |   |
| OH-2 | Overhead dock door 2 | EXT E | 120 | Interior slide bolt |   |   |   |   |   |   |   | DC-22 | 012 |   |   |
| OH-3 | Overhead dock door 3 | EXT E | 120 | Interior slide bolt |   |   |   |   |   |   |   | DC-23 | 013 |   |   |

… (more columns in the original file)

**Sheet: Intrusion Zones**

| INTRUSION ZONES, PANEL IDS-1 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| SY-101S Rev B   Issued 03/14/2023   Caliente Creek Veterinary Supply, Inc. |   |   |   |   |   |   |   |   |   |
| Zone | Tag | Location | Device Model | Zone Type | Partition | Cable ID | Install Date | Rev | Remarks |
| 001 | DC-01 | D-01 Front entry | GRI 195 recessed | 01 Entry/Exit | 1 | B-01 | 2021-08-12 | A |   |
| 002 | DC-03 | D-03 Employee entrance | GRI 195 recessed | 01 Entry/Exit | 1 | B-02 | 2021-08-12 | A |   |
| 003 | DC-04 | D-04 Corridor/Warehouse | GRI 195 recessed | 04 Interior follower | 1 | B-03 | 2021-08-12 | A |   |
| 004 | DC-05 | D-05 IT closet | GRI 195 recessed | 03 Perimeter | 1 | B-04 | 2021-08-12 | A |   |
| 005 | DC-06 | D-06 Dock man door | GRI 195 recessed | 03 Perimeter | 1 | B-05 | 2021-08-12 | A |   |
| 006 | DC-07 | D-07 Cage door | GRI 4400 armored | 01 Entry/Exit | 2 | B-06 | 2021-08-12 | A |   |
| 007 | DC-09 | D-09 Cooler door | GRI 4400 armored | 03 Perimeter | 1 | B-07 | 2023-03-07 | B |   |
| 008 | DC-10 | D-10 Returns door | GRI 195 recessed | 03 Perimeter | 1 | B-08 | 2021-08-12 | A |   |
| 009 | DC-11 | D-11 S emergency exit | GRI 195 recessed | 03 Perimeter | 1 | B-09 | 2021-08-12 | A |   |
| 010 | DC-12 | D-12 N emergency exit | GRI 195 recessed | 03 Perimeter | 1 | B-10 | 2021-08-12 | A |   |
| 011 | DC-21 | OH-1 | GRI 4532 floor track | 03 Perimeter | 1 | B-11 | 2021-08-12 | A |   |
| 012 | DC-22 | OH-2 | GRI 4532 floor track | 03 Perimeter | 1 | B-12 | 2021-08-12 | A |   |
| 013 | DC-23 | OH-3 | GRI 4532 floor track | 03 Perimeter | 1 | B-13 | 2021-08-12 | A |   |
| 014 | MD-01 | 101 Lobby | Bosch ISC-BDL2-WP12G | 04 Interior follower | 1 | B-14 | 2021-08-12 | A |   |
| 015 | MD-02 | 105 Corridor | Bosch ISC-BDL2-WP12G | 04 Interior follower | 1 | B-15 | 2021-08-12 | A |   |
| 016 | MD-03 | 120 Warehouse W, column 4/D | Bosch ISC-BDL2-WP12G | 04 Interior follower | 1 | B-16 | 2021-08-12 | A |   |
| 017 | MD-04 | 120 Warehouse E | Bosch ISC-BDL2-WP12G | 04 Interior follower | 1 | B-17 | 2021-08-12 | A |   |
| 018 | MD-05 | 121 Cage interior | Bosch ISC-BDL2-WP12G | 04 Interior follower | 2 | B-18 | 2021-08-12 | A |   |
| 019 | GB-01 | 101 Lobby storefront | Honeywell FG1625 | 03 Perimeter | 1 | B-19 | 2021-08-12 | A |   |
| 020 | HU-01 | 102 Customer service desk | USP HUB2B | 06 24-hr silent | 1 | B-20 | 2021-08-12 | A |   |
| 021 | SPARE |   |   |   |   |   |   |   |   |
| 022 | SPARE |   |   |   |   |   |   |   |   |
| 023 | SPARE |   |   |   |   |   |   |   |   |
| 024 | SPARE |   |   |   |   |   |   |   |   |
| 025 | SPARE |   |   |   |   |   |   |   |   |
| 026 | SPARE |   |   |   |   |   |   |   |   |
| 027 | SPARE |   |   |   |   |   |   |   |   |
| 028 | SPARE |   |   |   |   |   |   |   |   |
| 029 | SPARE |   |   |   |   |   |   |   |   |
| 030 | SPARE |   |   |   |   |   |   |   |   |
| 031 | SPARE |   |   |   |   |   |   |   |   |
| 032 | SPARE |   |   |   |   |   |   |   |   |

**Sheet: Keypads &amp; Sounders**

| KEYPADS AND SOUNDERS |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| SY-101S Rev B   Issued 03/14/2023   Caliente Creek Veterinary Supply, Inc. |   |   |   |   |   |   |   |   |   |   |
| Tag | Device | Location | Model | Address / Output | Partition | Mount Ht AFF | Cable ID | Install Date | Rev | Remarks |
| KP-1 | Keypad | 105 Corridor inside D-03 | Honeywell 6160 | Addr 16 | 1 | 4'-0" | K-01 | 2021-08-12 | A |   |
| KP-2 | Keypad | 120 at cage door D-07 | Honeywell 6160 | Addr 17 | 2 | 4'-0" | K-02 | 2021-08-12 | A |   |
| SR-1 | Siren, interior | 120 N wall | System Sensor P2RH | Bell output 1 | 1, 2 | 12'-0" | K-10 | 2021-08-12 | A |   |

**Sheet: Head-End**

| HEAD-END EQUIPMENT |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| SY-101S Rev B   Issued 03/14/2023   Caliente Creek Veterinary Supply, Inc. |   |   |   |   |   |   |   |   |
| Tag | Description | Location | Model | Capacity Type | Capacity | Used | Install Date | Remarks |
| HE-1 | Equipment rack, 42U | 109 |   |   |   |   | 2021-08-12 |   |
| ACP-1 | Access control panel | 109 N wall | Keyscan CA8500 | Reader ports | 8 | 6 | 2021-08-12 |   |
| IDS-1 | Intrusion panel | 109 N wall | Honeywell VISTA-32FBPT | Zones | 32 | 20 | 2021-08-12 |   |
| NVR-1 | Network video recorder | HE-1 | Hanwha XRN-1620SB1 | Channels | 16 | 12 | 2021-08-12 | 90-day retention |
| SW-1 | PoE switch, 24-port | HE-1 | Cisco CBS350-24P | PoE ports | 24 | 12 | 2021-08-12 | Isolated security VLAN |
| UPS-1 | UPS, 1500 VA | HE-1 | APC SMT1500RM2UC |   |   |   | 2021-08-12 | Battery replaced 2023-03-07 |

**Sheet: Counts**

| DEVICE COUNTS (match to count table on SY-101) |   |   |
|---|---|---|
| SY-101S Rev B   Issued 03/14/2023   Caliente Creek Veterinary Supply, Inc. |   |   |
| Prefix | Device | Qty |
| C | Camera | 12 |
| CR | Card Reader | 6 |
| EL | Electric Lock / Strike | 6 |
| RX | Request-To-Exit | 7 |
| DC | Door / O.H. Door Contact | 14 |
| MD | Motion Detector | 5 |
| GB | Glass-Break Detector | 1 |
| HU | Hold-Up Button | 1 |
| KP | Keypad | 2 |
| SR | Siren | 1 |

**Sheet: Retired**

| RETIRED TAGS (not reused) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| SY-101S Rev B   Issued 03/14/2023   Caliente Creek Veterinary Supply, Inc. |   |   |   |   |   |   |   |   |   |
| Tag | Device | Former Location | Model | Serial | Former Point | Removed | WO | Rev | Remarks |
| TS-01 | Cooler high-temp switch | 122 Cooler | Winland TA-1 |   | IDS zone 021 | 2023-03-07 | POS-23-0206 | B | Cooler temp moved to refrigeration controller. Zone 021 returned to spare |

## SY-101\_RevB.dxf

[Open the file](inputs/SY-101_RevB.dxf) · CAD drawing (DXF), 171 KB

```
Drawing with 415 objects on the layers 0, Defpoints, A-WALL, A-WALL-PATT, A-DOOR, A-GLAZ, A-COLS, A-EQPM, A-GRID, A-ANNO-ROOM, A-ANNO-DOOR, A-ANNO-DIMS, SY-CCTV, SY-ACCS, SY-INTR, SY-HEAD, SY-TABL, SY-ANNO, SY-REVS, G-TTLB
Text in the drawing:
LOBBY / WILL CALL
101
CUSTOMER SERVICE
102
OPERATIONS OFFICE
103
CONFERENCE
104
CORRIDOR
105
RESTROOM
106
RESTROOM
107
BREAK ROOM
108
IT / SECURITY
109
COMPLIANCE / RECORDS
110
JANITOR / ELEC
111
LOCKERS
112
WAREHOUSE
120
CONTROLLED DRUG CAGE
121
COOLER 36-46 F
122
RETURNS / QUARANTINE
123
CORRIDOR 105
EAST YARD / DOCK APPROACH
EMPLOYEE LOT
PUBLIC PARKING
SECURITY DEVICE LEGEND
C-##   CAMERA, INTERIOR DOME (CONE = AIM)
C-##   CAMERA, EXTERIOR DOME (CONE = AIM)
CR-##   CARD READER
EL-##   ELECTRIC LOCK / STRIKE
RX-##   REQUEST-TO-EXIT SENSOR
DC-##   DOOR / O.H. DOOR CONTACT
MD-##   MOTION DETECTOR (POINTS TO AIM)
GB-##   GLASS-BREAK DETECTOR
HU-##   HOLD-UP BUTTON, SILENT
KP-#   KEYPAD
SR-#   SIREN
ACP / IDS   CONTROL PANEL
HE-1   EQUIPMENT RACK (NVR-1, SW-1, UPS-1)
DOOR NUMBER (READER, LOCK, RX AND DC
CARRY THE DOOR NUMBER; OH-1 TO -3 = DC-21 TO -23)
DEVICE COUNT, THIS SHEET
PREFIX
DEVICE
QTY
C
CAMERA
12
CR
CARD READER
6
EL
ELECTRIC LOCK / STRIKE
6
RX
REQUEST-TO-EXIT
7
DC
DOOR / O.H. DOOR CONTACT
14
MD
MOTION DETECTOR
5
GB
GLASS-BREAK DETECTOR
1
HU
HOLD-UP BUTTON
1
KP
KEYPAD
2
SR
SIREN
1
REVISIONS
REV
DATE
DESCRIPTION
BY
A
08/19/2021
INITIAL RECORD DRAWING
BH
B
03/14/2023
AS-BUILT PER WO POS-23-0206: ADD C-12, DC-09
BH
REFERENCE DOCUMENTS
SY-101S   SECURITY DEVICE SCHEDULE (WORKBOOK)
SEC-STD-02   SECURITY DRAWING AND RECORD STANDARD
KS-01   KEY CONTROL SCHEDULE
CONFIDENTIAL SECURITY INFORMATION. DO NOT COPY OR DISTRIBUTE.
1
SECURITY DEVICE PLAN, LEVEL 1
SCALE: 3/16" = 1'-0"
0'
5'
10'
20'
40'
N
GENERAL NOTES
1.
CEILING AND WALL DEVICES ARE SHOWN AT INSTALLED POSITION. DOOR HARDWARE SYMBOLS ARE DIAGRAMMATIC.
2.
ALL SECURITY HOME RUNS TERMINATE IN ROOM 109. CABLING IS NOT SHOWN. SEE SCHEDULE SY-101S FOR CABLE IDS.
3.
ACP-1: 8 READER PORTS, 6 USED (D-01 THRU D-05, D-07).
4.
IDS-1: 32 ZONES, 20 USED. ZONES 021 THRU 032 SPARE. PARTITION 2 = CAGE 121.
5.
NVR-1: 16 CHANNELS, 12 USED.
6.
DOORS WITH KEYED CONTROL ONLY: D-06, D-08, D-10.
```

## SY-101\_redlines\_POS-26-0417.pdf

[Open the file](inputs/SY-101_redlines_POS-26-0417.pdf) · PDF, 520 KB

```
C-07
1  RELOCATE C-07
24'-0" E of Grid 3, 2'-0" N of Grid B
pendant from deck, aim NW at D-07
2  REMOVE C-10
cam + cable out
C-13
3  NEW C-13  pendant, aim E
12'-0" W of Grid 6, 12'-0" N of Grid C
C-14
4  NEW C-14  pendant, aim E
12'-0" W of Grid 6, 5'-6" N of Grid D
C-15
5  NEW C-15  NW corner Rm 123
wall mt, aim SE
6  C-09 new camera, same spot
and aim. See WO for model
CR-06
EL-06
KP-3
7  D-06 NOW ON ACCESS
CR-06 yard side
EL-06, KP-3 inside
RX-06, DC-06 exist. N/C
CR-08
EL-08
RX-08
DC-08
8  D-08 NOW ON ACCESS
CR-08 corridor side
EL-08, RX-08, DC-08
Rm 110 side
MD-03
9  RELOCATE MD-03 to N wall
14'-0" E of Grid 3, aim S
MD-06
10  NEW MD-06
SE corner Rm 123, aim NW
GB-02
11  NEW GB-02  ceiling
7'-0" E of Grid 2, 8'-0" N of Grid A
HU-02
12  NEW HU-02  under counter, staff side
8'-6" E of Grid 1, 13'-0" N of Grid A
13  SR-2 yard siren
NOT INSTALLED this WO
(no lift). Conduit stub only
FIELD RED-LINES
Poso Creek Alarm & Integration
WO POS-26-0417      base sheet SY-101 Rev B
C. Bailey   05/08/2026
Dims are to grid lines, field measured. Everything not marked is N/C.
```

## WO\_POS-26-0417\_closeout.pdf

[Open the file](inputs/WO_POS-26-0417_closeout.pdf) · PDF, 8 KB

```
--- page 1 of 2 ---
Poso Creek Alarm & Integration
2218 Gibson Yard Court, Bakersfield, CA 93308    service@posocreekalarm.com
WORK ORDER CLOSE-OUT
POS-26-0417
POS-26-0417  Caliente Creek Veterinary Supply
Page 1
Customer
Caliente Creek Veterinary Supply, Inc.
Site
4125 Standard Yard Road, Bakersfield
93308
Work order
POS-26-0417, opened 04/17/2026
On site
05/04/2026 to 05/08/2026
Lead tech
Carlos Bailey
Project mgr
Nathan Mills
Customer contact
Julie Cruz, Warehouse Manager
Base drawing
SY-101 Rev B
1. Work completed
Item numbers match the balloons on the red-line print.
Item
Date
Work
1
05/05
C-07 moved off column 4/C to pendant mount. Same camera, re-aimed at cage door D-07. Old run was short, so pulled new Cat6 V-16
and removed V-07.
2
05/06
C-10 removed, unit failed. Cable V-10 pulled out. Camera disposed by us.
3
05/06
C-13 installed for OH-1 / OH-2. Uses the NVR channel and switch port C-10 had.
4
05/06
C-14 installed for OH-2 / OH-3.
5
05/07
C-15 installed in Returns / Quarantine.
6
05/05
C-09 swapped for 5 MP unit. Same mount, cable, IP, channel. Old unit left with J. Cruz as a spare.
7
05/06
D-06 put on access control: CR-06, EL-06 added. Existing RX-06 and DC-06 reused. Keypad KP-3 added inside. Zone 005 changed
from type 03 to type 01 so staff can disarm at KP-3. Keyed cylinder stays, key set B1.
8
05/07
D-08 put on access control: CR-08, EL-08, RX-08, DC-08. Keyed cylinder stays, key set C2.
9
05/05
MD-03 moved from column 4/D to N wall. Same unit, existing cable had slack.
10
05/07
MD-06 installed in Returns / Quarantine.
11
05/04
GB-02 installed, Customer Service ceiling.
12
05/04
HU-02 installed under will-call counter. Silent, same response as HU-01.
13
--
SR-2 yard siren NOT INSTALLED. Lift not available. Conduit stub left, no device, no wire. Will come back on a new work order, est.
June.
--
05/08
UPS-1 battery cartridge replaced. Full system test.
2. Equipment installed or moved: cameras
Tag
Model
Serial
MAC
IP
NVR ch /
sw port
Cable
Mount
Ht AFF
C-07
Hanwha
XNV-6080R
ZKDR70GM500142
00:09:18:5A:21:34
10.20.40.107
7 / 7
V-16
Pendant
11'-0"
C-09
Hanwha
XNV-8080R
ZPW170GX300822
00:09:18:8C:40:1A
10.20.40.109
9 / 9
V-09
Wall
14'-0"
C-13
Hanwha
XNV-8080R
ZPW170GX300829
00:09:18:8C:40:27
10.20.40.113
10 / 10
V-13
Pendant
13'-0"
C-14
Hanwha
XNV-8080R
ZPW170GX300831
00:09:18:8C:40:2B
10.20.40.114
13 / 13
V-14
Pendant
13'-0"
C-15
Hanwha
XNV-8080R
ZPW170GX300836
00:09:18:8C:40:33
10.20.40.115
14 / 14
V-15
Wall
9'-0"
3. Access control
Door
Reader
Port
Lock
Fail mode
REX
Contact
Held open
Cable
D-06
CR-06, HID Signo
20
7
EL-06, HES 9600 rim
strike
Fail secure
RX-06 (exist.)
DC-06 (exist.)
30 sec
A-06
D-08
CR-08, HID Signo
20
8
EL-08, HES 5200 strike
Fail secure
RX-08, Bosch
DS160
DC-08, GRI 195
20 sec
A-08
Both doors locked 24/7, no unlock schedule.

--- page 2 of 2 ---
Poso Creek Alarm & Integration
2218 Gibson Yard Court, Bakersfield, CA 93308    service@posocreekalarm.com
WORK ORDER CLOSE-OUT
POS-26-0417
POS-26-0417  Caliente Creek Veterinary Supply
Page 2
4. Intrusion
Tag
Model
Zone
Type
Part.
Cable
Location / mount
DC-08
GRI 195 recessed
021
03 Perimeter
1
B-21
D-08 head, latch side
MD-06
Bosch ISC-BDL2-WP12G
022
04 Interior follower
1
B-22
Rm 123 SE corner, 8'-0" AFF
GB-02
Honeywell FG1625
023
03 Perimeter
1
B-23
Rm 102 ceiling, 9'-0" AFF
HU-02
USP HUB2B
024
06 24-hr silent
1
B-24
Rm 101 will-call counter, staff side
MD-03
Bosch ISC-BDL2-WP12G
016
04 Interior follower
1
B-16
Rm 120 N wall, 10'-0" AFF (moved)
DC-06
GRI 195 recessed
005
01 Entry/Exit (was 03)
1
B-05
D-06, not moved
KP-3
Honeywell 6160
Addr 18
--
1
K-03
Rm 120 inside D-06, 4'-0" AFF
5. Test results, 05/08/2026
Test
Result
All 24 zones tripped and restored at panel
Pass
Signals to central station, partitions 1 and 2, with HU-01 and HU-02 on test
Pass, 13:05 to 13:24
Card, REX, held-open and forced-door at D-01 to D-08
Pass
Free egress at D-06 and D-08 with power off
Pass
14 cameras online, recording and aimed. Views accepted by J. Cruz
Pass
UPS-1 on battery, 15 min
Pass
6. Sign-off
Lead tech
Carlos Bailey, 05/08/2026
Customer
Julie Cruz, 05/08/2026
```
