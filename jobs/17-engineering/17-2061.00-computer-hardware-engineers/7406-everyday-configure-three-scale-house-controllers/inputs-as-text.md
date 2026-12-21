# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CF-12\_Rev4\_Configuration\_Form.xlsx

[Open the file](inputs/CF-12_Rev4_Configuration_Form.xlsx) · Excel workbook, 12 KB

**Sheet: Site**

| Pinhook Instrument &amp; Computer, LLC    CF-12 Configuration Sheet |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| One sheet per controller. Add rows where needed. |   |   |   |   |   |   |   |   |
| Job no. |   |   | Customer |   |   | Site |   |   |
| Configured by |   |   | Date |   |   | Rev |   |   |
| A. Reports and outputs |   |   |   |   |   |   |   |   |
| Ref | Output | Form or media | Device | Device tag | Controller port | Notes |   |   |
| B. Modules fitted |   |   |   |   |   |   |   |   |
| Position | Part no. | Description | Jumpers / setting | Driven by (clause or tag) | Why this one |   |   |   |
| Chassis |   |   |   |   |   |   |   |   |
| Processor |   |   |   |   |   |   |   |   |
| Slot A |   |   |   |   |   |   |   |   |
| Slot B |   |   |   |   |   |   |   |   |
| Slot C |   |   |   |   |   |   |   |   |
| Slot D |   |   |   |   |   |   |   |   |
| DRV1 |   |   |   |   |   |   |   |   |
| DRV2 |   |   |   |   |   |   |   |   |
| Optical bay |   |   |   |   |   |   |   |   |
| TPM header |   |   |   |   |   |   |   |   |
| EVT1 |   |   |   |   |   |   |   |   |
| USB field |   |   |   |   |   |   |   |   |
| Supply |   |   |   |   |   |   |   |   |
| C. Port assignment (every port, used or not) |   |   |   |   |   |   |   |   |
| Port | Connected to | Device tag | Signal | Port settings | Run, ft | Cable part no. | State (on / off / open) | Notes |
| D. Drive sizing |   |   |   |   |   |   |   |   |
| Loads, last season | Growth | MB per load | Years | Other data, GB | System, GB | Total, GB | Minimum drive, GB | Drive fitted, GB |
| E. Security |   |   |   |   |   |   |   |   |
| Clause | Requirement | Hardware | Firmware or image setting | Notes |   |   |   |   |
| F. Supply check |   |   |   |   |   |   |   |   |
| Item | Qty | W each | W |   |   |   |   |   |
| Total |   |   | 0 |   |   |   |   |   |
| x 1.25 |   |   | 0 |   |   |   |   |   |
| Supply fitted |   |   |   |   |   |   |   |   |
| G. Parts and price |   |   |   |   |   |   |   |   |
| Part no. | Description | Qty | Unit cost | Cost | Unit sell | Sell |   |   |
| Total |   |   |   | 0 |   | 0 |   |   |

**Sheet: Rollup**

| CF-12 Job Rollup |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Job no. |   |   | Customer |   |   | Date |   |   |
| 1. Price |   |   |   |   |   |   |   |   |
| Controller / option | Configuration in one line | Cost | Sell | Margin % | Running sell total | Customer limit | Left under limit | In quote? (Y / N) |
| 2. Parts for the job |   |   |   |   |   |   |   |   |
| Part no. | Description | Qty needed | On hand | To order | Lead, weeks | Order by | Source | Notes |

## CPG-2026-03\_RevB\_Requirements.pdf

[Open the file](inputs/CPG-2026-03_RevB_Requirements.pdf) · PDF, 60 KB

```
--- page 1 of 2 ---
Scale-House Controllers: Purchase Requirements
Coteau Prairie Growers Cooperative, Inc.
P.O. Box 418, Rayne, Louisiana
Document CPG-2026-03, Revision B, March 10, 2026
Prepared by Joyce Hudson, General Manager. Money section approved by Raymond Williamson, Treasurer.
1. What we are buying
Three scale-house controllers, one each for our dryers at Rayne, Iota and Gueydan. They replace the desktop PCs that 
now read the scales and print tickets. Rayne has two truck scales (inbound and outbound). Iota and Gueydan have one 
scale each and weigh trucks in and out on it. The controllers must be running before first-crop rice comes in.
2. Reports and outputs
Samples of R1, R3, R4 and R6 are in the separate file of report samples.
Ref
Report
Form it must take
Rayne
Iota
Gueydan
R1
Scale ticket
Our pre-printed 3-part carbonless form, all three parts 
printed in one pass. White to the driver, yellow to the file, 
pink to the farm. One printer at each scale window.
2 windows
1 window
1 window
R2
Archive copy of 
every ticket
PDF/A file made on the controller when the ticket closes, 
with the four truck photos stored beside it.
Yes
Yes
Yes
R3
Daily position 
report
Letter-size page on the office laser printer, over the office 
network. Gueydan has no office printer; its report prints at 
Rayne.
Yes
Yes
At Rayne
R4
Sample-bag label
4 x 2 inch thermal label with bar code, on the label printer 
in the grading room. Gueydan samples are labeled at 
Rayne.
Yes
Yes
No
R5
Examiner's copy
Once a month, on write-once disc, handed to the 
warehouse examiner. CD-R, DVD-R or BD-R are all 
acceptable to him. Rayne makes the disc for all three sites. 
It holds that month's tickets (R2 PDF files, no photos) and 
daily reports. The disc itself is not encrypted.
Yes
No
No
R6
Accounting file
CSV sent nightly over the office network to the accounting 
server at Rayne. Iota and Gueydan also send their ticket 
PDFs to the Rayne controller each night. Photos stay at the 
site that took them.
Yes
Yes
Yes
R7
Driver display
Live weight on the existing outdoor display at each scale.
2 displays
1 display
1 display
3. Security
These come from our insurer's review after the break-in at Iota last fall. None of them is negotiable.
S1
No radio of any kind inside the cabinet: no Wi-Fi, Bluetooth or cellular, even if switched off. Gueydan reaches 
Rayne through our own cellular router, which is a separate box on the office network side and is already in 
place.
S2
Everything stored on the internal drives is encrypted (AES-256). The key is held in a TPM 2.0 chip in the 
controller, so that a drive pulled from the cabinet cannot be read.
S3
The controller starts only signed software from its internal drives. It does not start from USB, disc or the 
network. Setup screens need a password.
S4
USB is for the operator's keyboard and mouse only. No printers, adapters, drives or anything else on USB. USB 
ports not in use are turned off and physically covered.
S5
Cameras are on their own network ports on the controller. They do not share a switch or a port with the office 
network, and the controller does not pass traffic between the two.
CPG-2026-03 Rev B   Page 1

--- page 2 of 2 ---
S6
Cabinets lock, and opening the door is recorded with date and time.
S7
Network ports not in use are turned off.
4. Records
4.1
Each controller keeps its own site's ticket files and photos for seven years. Rayne also keeps the ticket PDFs 
received from the other two.
4.2
Size the storage on the 2025 load counts plus 15 percent, every year for seven years. Use the average photo size 
from your surveyor's test shots, four photos per load (two cameras, truck full and truck empty), and 0.2 MB for 
each ticket PDF. The other reports are too small to matter.
4.3
Losing one drive must not lose a ticket or stop the scale.
5. Existing equipment
5.1
We keep the scale indicators, outdoor displays, ticket printers, moisture meters, label printers, cameras, 
monitors, keyboards and mice we have. If it is cheaper overall to replace something than to connect to it, we 
will consider that.
5.2
Leave at least one serial port open on each controller for a future probe or second meter.
6. Money
6.1
The board has approved not more than $11,400 for the three controllers together, built and tested, before freight 
and sales tax. Installation is quoted and approved separately. There is no contingency behind this figure.
6.2
If the three controllers come in under that, we would like the following, in this order, as far down the list as the 
money goes. Each item is all or nothing, and please do not skip one to reach the next.
(a)  One spare internal drive on the shelf of each size used in the three controllers.
(b)  A battery hold-up module on every controller.
(c)  One spare impact ticket printer.
7. Delivery
Delivered to Rayne by June 12, 2026. The board meets on Thursday, March 26, 2026 and will act on the quotation that 
night.
CPG-2026-03 Rev B   Page 2
```

## EG-400\_Rev7\_Configuration\_Guide.pdf

[Open the file](inputs/EG-400_Rev7_Configuration_Guide.pdf) · PDF, 91 KB

```
--- page 1 of 2 ---
SH-400 Series Scale-House Controller: Configuration 
Guide
EG-400 Revision 7, January 14, 2026. Pinhook Instrument & Computer, LLC, Lafayette, Louisiana.
Changes in Rev 7: CM-2W added; PoE loads now counted at class figure; 20 mA jumper table corrected.
1. What makes up a unit
Every SH-400 is one chassis, one processor module, the expansion cards needed, two internal drives, a 24 
VDC supply, one KIT-M and the matching build labor line (LAB-2 or LAB-4). TPM, door switch and USB 
cover are ordered separately. The standard Linux image is included in the labor line. Cables to the 
customer's equipment are ordered separately, one per serial or parallel device. Twisted-pair field wiring for 
422 and 20 mA, and Cat 6 for cameras, is by the installer.
2. Chassis
SH-410
SH-420
Expansion slots
2 (A, B)
4 (A, B, C, D)
Internal drive positions
2 (DRV1, DRV2)
2 (DRV1, DRV2)
Optical / removable bay
None
1
On-board serial
COM1, COM2: RS-232, DB9M
COM1, COM2: RS-232, DB9M
On-board network
ETH1, ETH2: gigabit, not PoE
ETH1, ETH2: gigabit, not PoE
USB
4 ports, front field
4 ports, front field
Display
HDMI
HDMI
Other
TPM header; event input EVT1; keyed 
door
TPM header; event input EVT1; keyed 
door
Slot rules. A PoE card goes in slot A, which has the 24 V feed; one PoE card per unit. In the SH-420 a 
parallel card goes in slot C or D, where the cabinet has the DB25 knockout. In the SH-410 it goes in slot B. 
Other cards go in any slot. One card per slot. Added serial ports number upward from COM3, starting with 
the card nearest slot A. Parallel ports number from LPT1. PoE ports are P1 to P2 or P1 to P4. ETH1 is 
always the customer's office network.
3. Processor modules
Part
Use for
Report engine
Radio
CM-1
One scale, ticket printing and data files 
only
Text and CSV only. The PDF/A library 
is not available for Arm.
None
CM-2
Up to two scales and four still cameras
Text, CSV, PDF, PDF/A
None
CM-2W
Same as CM-2
Same as CM-2
Wi-Fi and Bluetooth on 
module, cannot be 
removed
CM-3
More than two scales, or recorded video
Text, CSV, PDF, PDF/A
None
CM-2, CM-2W and CM-3 support secure boot with our signed image. All modules work with TPM-2.
4. Expansion cards
Part
Ports
Notes
SER-4
4 x RS-232, DB9M
Not isolated
SER-22
2 x RS-232, DB9M, then 2 x RS-422/485, 
terminal
422 channels isolated. Channel mode jumper: 422 or 
485. Termination jumper RT on each channel.
SER-422
2 x RS-422/485, terminal
As the 422 half of SER-22
CL-2
2 x 20 mA current loop, terminal (CH1, CH2)
Jumper per channel. ACT: card sources the loop, for a 
passive device. PAS: device sources the loop. Use for 
displays up to 1,000 ft.
PAR-1 / PAR-2
1 or 2 x IEEE 1284, DB25F
10 ft cable maximum
EG-400 Rev 7   Pinhook Instrument & Computer, LLC   Internal use   Page 1

--- page 2 of 2 ---
Part
Ports
Notes
POE-2 / POE-4
2 or 4 x 802.3af, RJ45
Separate network controller. Ports not bridged to 
ETH1 or ETH2 in our image.
USB-4
4 x USB 3.0
Not covered by USB-LK
WIFI-1 / LTE-1
Radio cards
Antenna bulkhead needed
5. Drives and media
DRV1 and DRV2 are always fitted as a matched pair and mirrored (RAID 1). Usable space is that of one 
drive. Allow 40 GB for system and software, and choose a drive so that system plus customer data at end of 
life is not over 70 percent of rated capacity. Use decimal units, 1 GB = 1,000 MB.
The standard image encrypts the mirrored pair in software (AES-256) and seals the key in the TPM. This 
works on any SSD and needs a TPM-2 fitted. SED drives are for customers who call for encryption in the 
drive itself.
ODD-DV writes CD-R (700 MB) and DVD-R (4.7 GB). ODD-BD adds BD-R (25 GB). RMB-1 takes rewritable 
SSD carriers. All three use the same bay and the internal SATA port, not USB.
6. Security items
Item
What it does
TPM-2
Holds the drive key. Also measures startup when secure boot is on.
INT-1
Door switch to EVT1. The image logs open and close with date and time.
USB-LK
Locking cover over the front USB field. Keyboard and mouse cables pass through captive glands 
on USB1 and USB2; USB3 and USB4 are closed off.
Firmware settings
Set on the bench and recorded on the CF-12: secure boot; start from internal drives only; 
supervisor password; each USB and network port on or off.
Image settings
USB limited to keyboard and mouse class. Routing between network ports off.
7. Field wiring practice
RS-232 is for runs up to 50 ft. Past that use RS-422 or 20 mA, one channel per device. On a 422 channel 
that receives data over more than 100 ft, fit the RT jumper at our end. On a channel that only transmits, 
leave RT off; the far device has the terminator.
8. Supply sizing
Add the 24 V loads below for everything in the unit, multiply by 1.25, and use the smallest supply that covers 
the result. Cameras on a PoE card are counted at their class figure: Class 2 = 7 W each, Class 3 = 15.4 W 
each. Conversion losses are already in these figures.
Item
W
Item
W
Item
W
SH-410
5
SER-4
1.5
POE-4 (card only)
5
SH-420
8
SER-22
2
USB-4
2
CM-1
5
SER-422
1.5
WIFI-1
2
CM-2
12
CL-2
4
LTE-1
6
CM-2W
13
PAR-1, PAR-2
1
SSD or SED, each
2.5
CM-3
28
POE-2 (card only)
3
ODD-DV, ODD-BD
6
BAT-24 sits between the supply and the unit and does not change the supply size. TPM, door switch, 
keyboard and mouse are covered by the chassis figure.
EG-400 Rev 7   Pinhook Instrument & Computer, LLC   Internal use   Page 2
```

## Job2603\_Site\_Survey.xlsx

[Open the file](inputs/Job2603_Site_Survey.xlsx) · Excel workbook, 13 KB

**Sheet: Devices**

| Job 2603  Coteau Prairie Growers  Site survey |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| T. Armstrong. Rayne Mar 3, Iota and Gueydan Mar 4, 2026. Run = cable path measured from the controller cabinet location. |   |   |   |   |   |   |   |   |
| Tag | Site | Device | Make | Ports on the device | Connector | Port settings | Run, ft | Remarks |
| RA-01 | Rayne | Scale indicator, inbound | Rice Lake | RS-232 | DB9 | 9600-8-N-1 | 18 | Sends continuous weight string |
| RA-02 | Rayne | Scale indicator, outbound | Rice Lake | RS-232 | DB9 | 9600-8-N-1 | 42 | Same string as RA-01. In the far window, cable goes overhead |
| RA-03 | Rayne | Outdoor display, inbound | Older unit, label gone | 20 mA loop, passive, receive only | Terminals, + and - | 1200-7-E-1 | 160 | 2-wire. Pair already in conduit, tested good |
| RA-04 | Rayne | Outdoor display, outbound | Older unit, label gone | 20 mA loop, passive, receive only | Terminals, + and - | 1200-7-E-1 | 190 | Same as RA-03 |
| RA-05 | Rayne | Ticket printer, inbound window | Oki ML320 | Parallel only | Centronics 36F | n/a | 6 | No serial card, no USB. Prints all 3 parts cleanly, test sheet kept |
| RA-06 | Rayne | Ticket printer, outbound window | Oki ML320 | Parallel only | Centronics 36F | n/a | 9 | As RA-05. Both windows are on the one counter |
| RA-07 | Rayne | Moisture meter | DICKEY-john | RS-232 | DB9 | 9600-8-N-1 | 12 |   |
| RA-08 | Rayne | Label printer | Zebra | USB, RS-232 | DB9 (serial) | 9600-8-N-1 | 15 | On USB to the old PC today |
| RA-09 | Rayne | Camera, inbound, front | Axis | Ethernet, PoE 802.3af Class 2 | RJ45 | DHCP | 70 | Cat 6 pulled to cabinet location |
| RA-10 | Rayne | Camera, inbound, top | Axis | Ethernet, PoE 802.3af Class 2 | RJ45 | DHCP | 85 | Cat 6 pulled |
| RA-11 | Rayne | Camera, outbound, front | Axis | Ethernet, PoE 802.3af Class 2 | RJ45 | DHCP | 110 | Cat 6 pulled |
| RA-12 | Rayne | Camera, outbound, top | Axis | Ethernet, PoE 802.3af Class 2 | RJ45 | DHCP | 120 | Cat 6 pulled |
| RA-13 | Rayne | Office network jack |   | Ethernet, gigabit | RJ45 | DHCP | 20 | Laser printer and accounting server are on this network |
| RA-14 | Rayne | Monitor, keyboard, mouse | Dell | HDMI, 2 x USB | HDMI, USB-A |   | 4 | Staying |
| IO-01 | Iota | Scale indicator | Rice Lake | RS-232, RS-422 | DB9 (232), terminals (422) | 9600-8-N-1 | 210 | Indicator is in the pit house across the drive. 2 shielded pairs in conduit, tested good |
| IO-02 | Iota | Outdoor display | Rice Lake | RS-422, receive only | Terminals | 1200-7-E-1 | 260 | Terminator built in. 1 shielded pair in conduit, tested good |
| IO-03 | Iota | Ticket printer | Oki ML320 Turbo | Parallel, USB, RS-232 (card fitted) | DB25F (serial) | 9600-8-N-1 | 12 | Serial card works, ran a self-test on it |
| IO-04 | Iota | Moisture meter | DICKEY-john | RS-232 | DB9 | 9600-8-N-1 | 15 |   |
| IO-05 | Iota | Label printer | Zebra | USB, RS-232 | DB9 (serial) | 9600-8-N-1 | 18 |   |
| IO-06 | Iota | Camera, front | Axis | Ethernet, PoE 802.3af Class 2 | RJ45 | DHCP | 95 | Cat 6 pulled |
| IO-07 | Iota | Camera, top | Axis | Ethernet, PoE 802.3af Class 2 | RJ45 | DHCP | 100 | Cat 6 pulled |
| IO-08 | Iota | Office network jack |   | Ethernet, gigabit | RJ45 | DHCP | 15 | Laser printer is on this network. Link to Rayne is through their own firewall |
| IO-09 | Iota | Monitor, keyboard, mouse | HP | HDMI, 2 x USB | HDMI, USB-A |   | 4 | Staying |
| GU-01 | Gueydan | Scale indicator | Cardinal | RS-232 | DB9 | 9600-8-N-1 | 14 | Ethernet option not fitted |
| GU-02 | Gueydan | Outdoor display | Older unit, same as Rayne | 20 mA loop, passive, receive only | Terminals, + and - | 1200-7-E-1 | 130 | Pair in conduit, tested good |
| GU-03 | Gueydan | Ticket printer | Oki ML320 | Parallel only | Centronics 36F | n/a | 7 | Ribbon dry, otherwise fine |
| GU-04 | Gueydan | Moisture meter | Motomco | None |   |   |   | Read by eye, typed in. Stays that way |
| GU-05 | Gueydan | Camera, front | Axis | Ethernet, PoE 802.3af Class 2 | RJ45 | DHCP | 60 | Cat 6 pulled |
| GU-06 | Gueydan | Camera, top | Axis | Ethernet, PoE 802.3af Class 2 | RJ45 | DHCP | 65 | Cat 6 pulled |
| GU-07 | Gueydan | Cellular router, co-op owned | Cradlepoint | Ethernet, gigabit | RJ45 | DHCP | 8 | Office network side. On the wall, own power |
| GU-08 | Gueydan | Monitor, keyboard, mouse | Dell | HDMI, 2 x USB | HDMI, USB-A |   | 4 | Staying |

**Sheet: 2025 loads**

| Loads weighed, 2025 season, from the co-op's ticket log |   |   |   |
|---|---|---|---|
| Month | Rayne | Iota | Gueydan |
| Jan-Jun | 0 | 0 | 0 |
| Jul | 1104 | 498 | 236 |
| Aug | 2716 | 1226 | 629 |
| Sep | 1387 | 603 | 281 |
| Oct | 642 | 287 | 118 |
| Nov | 391 | 166 | 46 |
| Dec | 0 | 0 | 0 |
| Total | 6240 | 2780 | 1310 |
| One load = one ticket. Voided tickets not counted. |   |   |   |

**Sheet: Test shots**

| Camera test shots, JPEG at the co-op's chosen quality setting |   |   |   |   |
|---|---|---|---|---|
| Camera | Shot | Time | File | Size, MB |
| RA-09 | 1 | 2026-03-03 10:05 | RA09\_1005.jpg | 1.55 |
| RA-09 | 2 | 2026-03-03 10:12 | RA09\_1012.jpg | 1.56 |
| RA-09 | 3 | 2026-03-03 10:19 | RA09\_1019.jpg | 1.96 |
| RA-09 | 4 | 2026-03-03 10:23 | RA09\_1023.jpg | 1.31 |
| RA-10 | 1 | 2026-03-03 10:30 | RA10\_1030.jpg | 1.78 |
| RA-10 | 2 | 2026-03-03 10:37 | RA10\_1037.jpg | 1.31 |
| RA-10 | 3 | 2026-03-03 10:41 | RA10\_1041.jpg | 2.05 |
| RA-10 | 4 | 2026-03-03 10:48 | RA10\_1048.jpg | 1.85 |
| RA-11 | 1 | 2026-03-03 10:55 | RA11\_1055.jpg | 2.11 |
| RA-11 | 2 | 2026-03-03 10:59 | RA11\_1059.jpg | 1.7 |
| RA-11 | 3 | 2026-03-03 11:06 | RA11\_1106.jpg | 1.9 |
| RA-11 | 4 | 2026-03-03 11:13 | RA11\_1113.jpg | 1.75 |
| RA-12 | 1 | 2026-03-03 11:17 | RA12\_1117.jpg | 1.65 |
| RA-12 | 2 | 2026-03-03 11:24 | RA12\_1124.jpg | 1.84 |
| RA-12 | 3 | 2026-03-03 11:31 | RA12\_1131.jpg | 1.53 |
| RA-12 | 4 | 2026-03-03 11:35 | RA12\_1135.jpg | 1.73 |
| IO-06 | 1 | 2026-03-04 09:21 | IO06\_0921.jpg | 1.95 |
| IO-06 | 2 | 2026-03-04 09:28 | IO06\_0928.jpg | 1.81 |
| IO-06 | 3 | 2026-03-04 09:32 | IO06\_0932.jpg | 1.71 |
| IO-06 | 4 | 2026-03-04 09:39 | IO06\_0939.jpg | 2.28 |
| IO-07 | 1 | 2026-03-04 09:46 | IO07\_0946.jpg | 1.81 |
| IO-07 | 2 | 2026-03-04 09:50 | IO07\_0950.jpg | 1.67 |
| IO-07 | 3 | 2026-03-04 09:57 | IO07\_0957.jpg | 1.84 |
| IO-07 | 4 | 2026-03-04 10:04 | IO07\_1004.jpg | 1.68 |
| GU-05 | 1 | 2026-03-04 14:58 | GU05\_1458.jpg | 1.72 |
| GU-05 | 2 | 2026-03-04 15:05 | GU05\_1505.jpg | 1.72 |
| GU-05 | 3 | 2026-03-04 15:12 | GU05\_1512.jpg | 2.25 |
| GU-05 | 4 | 2026-03-04 15:16 | GU05\_1516.jpg | 1.8 |
| GU-06 | 1 | 2026-03-04 15:23 | GU06\_1523.jpg | 1.84 |
| GU-06 | 2 | 2026-03-04 15:30 | GU06\_1530.jpg | 1.95 |
| GU-06 | 3 | 2026-03-04 15:34 | GU06\_1534.jpg | 2.24 |
| GU-06 | 4 | 2026-03-04 15:41 | GU06\_1541.jpg | 1.75 |
| Average |   |   |   | 1.8 |

## PL-2026-03\_Price\_List.xlsx

[Open the file](inputs/PL-2026-03_Price_List.xlsx) · Excel workbook, 11 KB

**Sheet: SH-400**

| Pinhook Instrument &amp; Computer, LLC |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Price list PL-2026-03, effective March 2, 2026. SH-400 series. Unit prices in US dollars. Stock count March 13, 2026. |   |   |   |   |   |   |   |   |
| Group | Part no. | Description | Our cost | List sell | On hand | Lead time, weeks | Source | Note |
| Chassis | SH-410 | Controller chassis, 2-slot carrier, keyed steel cabinet | 640 | 985 | 2 | 5 | In-house / Acadian Sheet Metal |   |
| Chassis | SH-420 | Controller chassis, 4-slot carrier, optical bay, keyed steel cabinet | 860 | 1325 | 1 | 5 | In-house / Acadian Sheet Metal |   |
| Processor | CM-1 | Processor module, Arm quad-core, 4 GB | 165 | 255 | 4 | 4 | Northgate Module | No PDF/A engine, see EG-400 sec. 3 |
| Processor | CM-2 | Processor module, x86 quad-core, 8 GB | 318 | 490 | 2 | 6 | Northgate Module |   |
| Processor | CM-2W | Processor module, x86 quad-core, 8 GB, Wi-Fi/Bluetooth on module | 336 | 515 | 3 | 6 | Northgate Module |   |
| Processor | CM-3 | Processor module, x86 i3-class, 16 GB | 560 | 860 | 0 | 8 | Northgate Module |   |
| Expansion card | SER-4 | Serial card, 4 x RS-232 (DB9) | 118 | 185 | 3 | 3 | Delmar Interface |   |
| Expansion card | SER-22 | Serial card, 2 x RS-232 (DB9) + 2 x isolated RS-422/485 (terminal) | 164 | 255 | 1 | 3 | Delmar Interface |   |
| Expansion card | SER-422 | Serial card, 2 x isolated RS-422/485 (terminal) | 132 | 205 | 2 | 3 | Delmar Interface |   |
| Expansion card | CL-2 | Current loop card, 2 x 20 mA (terminal), active/passive by jumper | 148 | 230 | 1 | 4 | Delmar Interface |   |
| Expansion card | PAR-1 | Parallel card, 1 x IEEE 1284 (DB25F) | 72 | 115 | 2 | 3 | Delmar Interface |   |
| Expansion card | PAR-2 | Parallel card, 2 x IEEE 1284 (DB25F) | 96 | 150 | 1 | 3 | Delmar Interface |   |
| Expansion card | POE-2 | Ethernet card, 2 x 802.3af PoE | 124 | 195 | 2 | 4 | Delmar Interface |   |
| Expansion card | POE-4 | Ethernet card, 4 x 802.3af PoE | 188 | 290 | 0 | 4 | Delmar Interface |   |
| Expansion card | USB-4 | USB 3.0 card, 4-port | 58 | 92 | 3 | 2 | Delmar Interface |   |
| Expansion card | WIFI-1 | Wi-Fi/Bluetooth card with bulkhead antenna | 74 | 118 | 1 | 3 | Delmar Interface |   |
| Expansion card | LTE-1 | Cellular LTE card with bulkhead antenna | 212 | 328 | 1 | 5 | Delmar Interface | Carrier SIM not included |
| Drives and media | SSD-240 | Solid-state drive, industrial, 240 GB | 84 | 129 | 6 | 2 | Gulf States Component |   |
| Drives and media | SSD-480 | Solid-state drive, industrial, 480 GB | 138 | 212 | 2 | 2 | Gulf States Component |   |
| Drives and media | SSD-960 | Solid-state drive, industrial, 960 GB | 239 | 368 | 1 | 3 | Gulf States Component |   |
| Drives and media | SSD-1920 | Solid-state drive, industrial, 1.92 TB | 425 | 654 | 0 | 3 | Gulf States Component |   |
| Drives and media | SED-480 | Self-encrypting drive, industrial, 480 GB | 196 | 302 | 0 | 5 | Gulf States Component |   |
| Drives and media | SED-960 | Self-encrypting drive, industrial, 960 GB | 318 | 490 | 0 | 5 | Gulf States Component |   |
| Drives and media | ODD-DV | Optical writer, slimline SATA, CD-R/DVD-R | 48 | 78 | 2 | 2 | Gulf States Component | SH-420 only |
| Drives and media | ODD-BD | Optical writer, slimline SATA, CD-R/DVD-R/BD-R | 112 | 175 | 0 | 3 | Gulf States Component | SH-420 only |
| Drives and media | RMB-1 | Removable drive bay, 2.5 in, with one carrier | 66 | 104 | 1 | 3 | Gulf States Component | SH-420 only, uses optical bay |
| Security | TPM-2 | TPM 2.0 module, plugs on carrier header | 22 | 38 | 5 | 2 | Northgate Module |   |
| Security | INT-1 | Cabinet door switch kit, wired to event input | 18 | 32 | 4 | 1 | Gulf States Component |   |
| Security | USB-LK | USB field cover, locking, 2 captive cable pass-throughs | 34 | 58 | 2 | 3 | In-house / Acadian Sheet Metal |   |
| Power | PS-60 | Supply, 120 VAC in, 24 VDC 60 W, DIN rail | 54 | 88 | 3 | 2 | Gulf States Component |   |
| Power | PS-120 | Supply, 120 VAC in, 24 VDC 120 W, DIN rail | 86 | 138 | 2 | 2 | Gulf States Component |   |
| Power | BAT-24 | Battery hold-up module, 24 VDC, 15 min | 158 | 245 | 0 | 4 | Gulf States Component |   |
| Cables and kits | CBL-S25 | Serial cable, DB9F to DB9M, shielded, 25 ft | 11 | 19 | 8 | 1 | Gulf States Component |   |
| Cables and kits | CBL-S50 | Serial cable, DB9F to DB9M, shielded, 50 ft | 17 | 29 | 3 | 1 | Gulf States Component |   |
| Cables and kits | CBL-P25 | Serial cable, DB9F to DB25M, shielded, 25 ft | 13 | 22 | 2 | 1 | Gulf States Component |   |
| Cables and kits | CBL-PAR10 | Parallel cable, DB25M to Centronics 36M, 10 ft | 12 | 21 | 4 | 2 | Gulf States Component |   |
| Cables and kits | KIT-M | Mounting, gland and terminal kit, one per controller | 14 | 25 | 5 | 1 | In-house / Acadian Sheet Metal |   |
| Printers | PRN-IMP | Impact printer, 24-pin, RS-232 and USB, multipart forms | 428 | 659 | 0 | 3 | Gulf States Component |   |
| Labor | LAB-2 | Build, load image, 48 h burn-in, 2-slot controller | 210 | 325 | n/a | n/a | In-house |   |
| Labor | LAB-4 | Build, load image, 48 h burn-in, 4-slot controller | 255 | 395 | n/a | n/a | In-house |   |

**Sheet: SH-300 service**

| SH-300 series. Service parts for units in the field only. Not for new builds, will not fit SH-400. |   |   |   |   |
|---|---|---|---|---|
| Part no. | Description | Our cost | List sell | On hand |
| SH3-CB | SH-300 carrier board, exchange | 410 | 650 | 1 |
| SH3-S2 | SH-300 serial riser, 2 x RS-232 | 61 | 98 | 4 |
| SH3-PS | SH-300 supply, 12 VDC 40 W | 38 | 64 | 3 |
| SH3-CF8 | CompactFlash, 8 GB, imaged | 29 | 52 | 6 |
| SH3-FAN | SH-300 fan kit | 11 | 21 | 5 |
| SH3-LB | SH-300 clock battery | 3 | 8 | 12 |

## Report\_Samples\_R1\_R3\_R4\_R6.pdf

[Open the file](inputs/Report_Samples_R1_R3_R4_R6.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
R1  Scale ticket
Form CPG-14, 8.5 x 5.5 in, 3-part carbonless, tractor-feed edges. Shown reduced. Boxes are pre-printed, typewriter text is printed.
COTEAU PRAIRIE GROWERS COOPERATIVE, INC.
Scale Ticket     Rayne  -  Iota  -  Gueydan
TICKET NO.
R25-02697
DATE
08/19/2025
GROWER NO.
0137
FARM / FIELD
HENRY 40 N
TRUCK
T-22
COMMODITY
LG ROUGH RICE
TIME IN
10:42
TIME OUT
11:07
SCALE
RA-IN / RA-OUT
GROSS LB
78,460
TARE LB
27,320
NET LB
51,140
MOISTURE %
18.6
TEST WT
45.2
BIN / PIT
PIT 2
Weigher
Driver
WHITE: DRIVER     YELLOW: CO-OP FILE     PINK: FARM
R4  Sample-bag label
4 x 2 in direct thermal, Code 128. Printer takes ZPL.
R25-02697
Grower 0137   T-22   08/19/2025
LG ROUGH RICE   M 18.6   PIT 2

--- page 2 of 2 ---
R3  Daily position report
Letter size, one page per site per day, office laser printer.
COTEAU PRAIRIE GROWERS COOPERATIVE, INC.
DAILY POSITION   SITE: RAYNE   DATE: 08/19/2025   PAGE 1 OF 1
BIN     CLASS             OPENING LB   RECEIVED LB    SHIPPED LB    CLOSING LB
------------------------------------------------------------------------------
R-01    LG ROUGH           2,481,600       612,340             0     3,093,940
R-02    LG ROUGH           3,102,450             0       498,200     2,604,250
R-03    LG ROUGH           1,874,900     1,204,660             0     3,079,560
R-04    LG ROUGH             402,180       986,420             0     1,388,600
R-05    MG ROUGH           1,655,300       204,880             0     1,860,180
R-06    MG ROUGH             918,740             0       151,600       767,140
R-07    SEED                 312,500             0             0       312,500
R-08    LG ROUGH                   0       731,180             0       731,180
------------------------------------------------------------------------------
TOTAL                     10,747,670     3,739,480       649,800    13,837,350
TICKETS ISSUED: 74     FIRST: R25-02648     LAST: R25-02721     VOID: 1
PREPARED BY ______________________   CHECKED BY ______________________
R6  Accounting file
CSV, one row per ticket, sent nightly by SFTP to the accounting server at Rayne. First rows of RA_20250819.csv:
ticket,site,date,time_in,time_out,grower,truck,commodity,gross_lb,tare_lb,net_lb,moisture,test_wt
R25-02695,RA,2025-08-19,10:31,10:55,0088,T-09,LGR,80120,27940,52180,19.1,45.0
R25-02696,RA,2025-08-19,10:36,11:02,0212,H-3,LGR,76880,26700,50180,17.9,45.6
R25-02697,RA,2025-08-19,10:42,11:07,0137,T-22,LGR,78460,27320,51140,18.6,45.2
```
