# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Job2603\_CF-12.xlsx

[Open the file](output/Job2603_CF-12.xlsx) · Excel workbook, 34 KB

**Sheet: Rayne**

| Pinhook Instrument &amp; Computer, LLC    CF-12 Configuration Sheet |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| One sheet per controller. Add rows where needed. |   |   |   |   |   |   |   |   |
| Job no. | 2603 |   | Customer | Coteau Prairie Growers Cooperative, Inc. |   | Site | Rayne |   |
| Configured by | Jordan |   | Date | 2026-03-17 |   | Rev | A |   |
| A. Reports and outputs |   |   |   |   |   |   |   |   |
| Ref | Output | Form or media | Device | Device tag | Controller port | Notes |   |   |
| R1 | Scale ticket, inbound window | Form CPG-14, 8.5 x 5.5 in, 3-part carbonless, tractor feed | Oki ML320 impact printer | RA-05 | LPT1 | All 3 parts in one pass. |   |   |
| R1 | Scale ticket, outbound window | Form CPG-14, as above | Oki ML320 impact printer | RA-06 | LPT2 | All 3 parts in one pass. |   |   |
| R2 | Archive copy of every ticket, with 4 truck photos | PDF/A file and 4 JPEGs on the internal drives | DRV1 and DRV2, mirrored | Internal | Internal | Photos come in on P1 to P4. Ticket PDFs from Iota and Gueydan are kept here too. |   |   |
| R3 | Daily position report | Letter page, plain paper | Office laser printer | On network, by RA-13 | ETH1 | Gueydan's report prints here as well. |   |   |
| R4 | Sample-bag label | 4 x 2 in direct thermal, Code 128, ZPL | Zebra label printer | RA-08 | COM4 | Moves from USB to serial (S4). Gueydan samples are labeled here. |   |   |
| R5 | Examiner's monthly disc, all three sites | DVD-R, 4.7 GB, not encrypted | ODD-DV writer | Internal | Optical bay (internal SATA) | August at 2025 loads + 15% is 1.05 GB of ticket PDFs: too big for a CD-R (0.7 GB), fits one DVD-R. |   |   |
| R6 | Accounting file | CSV by SFTP, nightly | Accounting server | On network, by RA-13 | ETH1 | Also receives ticket PDFs and daily reports from Iota and Gueydan; the reports are needed for R5. |   |   |
| R7 | Live weight, inbound | Outdoor display | Older 20 mA display | RA-03 | Slot C, CH1 | Weight from RA-01 (COM1). |   |   |
| R7 | Live weight, outbound | Outdoor display | Older 20 mA display | RA-04 | Slot C, CH2 | Weight from RA-02 (COM2). |   |   |
| B. Modules fitted |   |   |   |   |   |   |   |   |
| Position | Part no. | Description | Jumpers / setting | Driven by (clause or tag) | Why this one |   |   |   |
| Chassis | SH-420 | Controller chassis, 4-slot carrier, optical bay, keyed steel cabinet | None | R5, RA-01 to RA-12 | Rayne needs 4 cards and a disc writer. The SH-410 has 2 slots and no disc bay. All 4 slots are used. |   |   |   |
| Processor | CM-2 | Processor module, x86 quad-core, 8 GB | Secure boot ON. See section E. | R2, S1, S3 | Makes PDF/A, which CM-1 cannot. No radio, unlike CM-2W. 2 scales and 4 cameras is its limit, so CM-3 is not needed. |   |   |   |
| Slot A | POE-4 | Ethernet card, 4 x 802.3af PoE | None | S5, RA-09 to RA-12 | 4 cameras on their own powered ports, off the office network. PoE must be in slot A. |   |   |   |
| Slot B | SER-4 | Serial card, 4 x RS-232 (DB9) | None | RA-07, RA-08, 5.2 | 4 RS-232 devices plus 1 open port is 5; the chassis has 2. SER-22 costs \$70 more and would leave no RS-232 port open. |   |   |   |
| Slot C | CL-2 | Current loop card, 2 x 20 mA (terminal), active/passive by jumper | CH1: ACT<br>CH2: ACT | R7, RA-03, RA-04 | Both displays are passive 20 mA loops, so the card sources the current. One channel each. |   |   |   |
| Slot D | PAR-2 | Parallel card, 2 x IEEE 1284 (DB25F) | None | R1, RA-05, RA-06 | Both ticket printers are parallel only. One card serves both windows. Must be slot C or D. |   |   |   |
| DRV1 | SSD-960 | Solid-state drive, industrial, 960 GB | RAID 1 with DRV2, encrypted | R2, S2, 4.1 to 4.3 | 418 GB at year 7. A 480 GB drive would be 87% full; our limit is 70%. |   |   |   |
| DRV2 | SSD-960 | Solid-state drive, industrial, 960 GB | RAID 1 with DRV1, encrypted | 4.3 | Mirror. One drive can fail without losing a ticket or stopping the scale. |   |   |   |
| Optical bay | ODD-DV | Optical writer, slimline SATA, CD-R/DVD-R | Start from disc OFF | R5 | Writes DVD-R, which holds the busiest month. ODD-BD costs \$97 more for space this job does not need. |   |   |   |
| TPM header | TPM-2 | TPM 2.0 module, plugs on carrier header | Drive key sealed | S2, S3 | Holds the drive key, so a pulled drive cannot be read. |   |   |   |
| EVT1 | INT-1 | Cabinet door switch kit, wired to event input | Door log ON | S6 | Records each door opening with date and time. |   |   |   |
| USB field | USB-LK | USB field cover, locking, 2 captive cable pass-throughs | USB1, USB2 ON<br>USB3, USB4 OFF | S4 | Covers the unused USB ports and locks in the keyboard and mouse cables. |   |   |   |
| Supply | PS-120 | Supply, 120 VAC in, 24 VDC 120 W, DIN rail | None | EG-400 sec. 8 | Needs 88 W with margin. PS-60 is too small. |   |   |   |
| C. Port assignment (every port, used or not) |   |   |   |   |   |   |   |   |
| Port | Connected to | Device tag | Signal | Port settings | Run, ft | Cable part no. | State (on / off / open) | Notes |
| COM1 | Scale indicator, inbound | RA-01 | RS-232 | 9600-8-N-1 | 18 | CBL-S25 | On | Continuous weight string |
| COM2 | Scale indicator, outbound | RA-02 | RS-232 | 9600-8-N-1 | 42 | CBL-S50 | On | 42 ft overhead; 50 ft is the RS-232 limit |
| ETH1 | Office network jack | RA-13 | Ethernet, gigabit | DHCP | 20 | Cat 6, by installer | On | Laser printer, accounting server, files from Iota and Gueydan |
| ETH2 | Nothing | n/a | Ethernet | n/a | n/a | None | Off | Off in firmware (S7) |
| USB1 | Keyboard | RA-14 | USB | n/a | 4 | Device's own cable | On | Through USB-LK gland |
| USB2 | Mouse | RA-14 | USB | n/a | 4 | Device's own cable | On | Through USB-LK gland |
| USB3 | Nothing | n/a | USB | n/a | n/a | None | Off | Off in firmware, closed by USB-LK |
| USB4 | Nothing | n/a | USB | n/a | n/a | None | Off | Off in firmware, closed by USB-LK |
| HDMI | Monitor (Dell) | RA-14 | HDMI | n/a | 4 | Device's own cable | On | Existing monitor |
| EVT1 | Cabinet door switch | INT-1 | Contact | n/a | n/a | In INT-1 kit | On | Inside the cabinet |
| P1 (slot A) | Camera, inbound, front | RA-09 | Ethernet, PoE Class 2 | DHCP | 70 | Cat 6, by installer | On | Camera network only |
| P2 (slot A) | Camera, inbound, top | RA-10 | Ethernet, PoE Class 2 | DHCP | 85 | Cat 6, by installer | On | Camera network only |
| P3 (slot A) | Camera, outbound, front | RA-11 | Ethernet, PoE Class 2 | DHCP | 110 | Cat 6, by installer | On | Camera network only |
| P4 (slot A) | Camera, outbound, top | RA-12 | Ethernet, PoE Class 2 | DHCP | 120 | Cat 6, by installer | On | Camera network only |
| COM3 (slot B) | Moisture meter | RA-07 | RS-232 | 9600-8-N-1 | 12 | CBL-S25 | On | First port on SER-4 |
| COM4 (slot B) | Label printer | RA-08 | RS-232 | 9600-8-N-1 | 15 | CBL-S25 | On | Use the printer's serial port, not USB |
| COM5 (slot B) | Nothing | Future | RS-232 | Set when used | n/a | None | Open | Kept for a probe or second meter (5.2) |
| COM6 (slot B) | Nothing | Future | RS-232 | Set when used | n/a | None | Open | Second spare |
| CH1 (slot C) | Outdoor display, inbound | RA-03 | 20 mA loop, send only | 1200-7-E-1 | 160 | Pair in conduit, by installer | On | Jumper ACT. Match + and -. |
| CH2 (slot C) | Outdoor display, outbound | RA-04 | 20 mA loop, send only | 1200-7-E-1 | 190 | Pair in conduit, by installer | On | Jumper ACT. Match + and -. |
| LPT1 (slot D) | Ticket printer, inbound window | RA-05 | IEEE 1284 parallel | n/a | 6 | CBL-PAR10 | On | 10 ft cable maximum |
| LPT2 (slot D) | Ticket printer, outbound window | RA-06 | IEEE 1284 parallel | n/a | 9 | CBL-PAR10 | On | Only 1 ft to spare. Do not move the cabinet away from this printer. |
| D. Drive sizing |   |   |   |   |   |   |   |   |
| Loads, last season | Growth | MB per load | Years | Other data, GB | System, GB | Total, GB | Minimum drive, GB | Drive fitted, GB |
| 6240 | 0.15 | 7.4 | 7 | 6.5849 | 40 | 418.302 | 597.574 | 960 |
| MB per load = 4 photos x 1.80 MB (average of the 32 test shots) + 0.2 MB ticket PDF. Other data = Iota and Gueydan ticket PDFs kept at Rayne for 7 years. Growth is a flat 15% on 2025 for every year (4.2). Minimum drive = total / 70%. |   |   |   |   |   |   |   |   |
| E. Security |   |   |   |   |   |   |   |   |
| Clause | Requirement | Hardware | Firmware or image setting | Notes |   |   |   |   |

… (41 more rows in the original file)

**Sheet: Iota**

| Pinhook Instrument &amp; Computer, LLC    CF-12 Configuration Sheet |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| One sheet per controller. Add rows where needed. |   |   |   |   |   |   |   |   |
| Job no. | 2603 |   | Customer | Coteau Prairie Growers Cooperative, Inc. |   | Site | Iota |   |
| Configured by | Jordan |   | Date | 2026-03-17 |   | Rev | A |   |
| A. Reports and outputs |   |   |   |   |   |   |   |   |
| Ref | Output | Form or media | Device | Device tag | Controller port | Notes |   |   |
| R1 | Scale ticket | Form CPG-14, 8.5 x 5.5 in, 3-part carbonless, tractor feed | Oki ML320 Turbo impact printer | IO-03 | COM1 | All 3 parts in one pass. Uses the serial card already in the printer. |   |   |
| R2 | Archive copy of every ticket, with 4 truck photos | PDF/A file and 4 JPEGs on the internal drives | DRV1 and DRV2, mirrored | Internal | Internal | Photos come in on P1 and P2 and stay here. Ticket PDFs also go to Rayne nightly. |   |   |
| R3 | Daily position report | Letter page, plain paper | Office laser printer | On network, by IO-08 | ETH1 | Prints at Iota. |   |   |
| R4 | Sample-bag label | 4 x 2 in direct thermal, Code 128, ZPL | Zebra label printer | IO-05 | COM3 | On serial, not USB (S4). |   |   |
| R5 | Examiner's monthly disc | Made at Rayne | None at this site | n/a | n/a | No disc writer here. |   |   |
| R6 | Accounting file | CSV by SFTP, nightly | Accounting server at Rayne | On network, by IO-08 | ETH1 | Also send the ticket PDFs and the daily report to Rayne each night. Rayne needs both for R5. |   |   |
| R7 | Live weight | Outdoor display | Rice Lake RS-422 display | IO-02 | COM6 | Weight from IO-01 (COM5). |   |   |
| B. Modules fitted |   |   |   |   |   |   |   |   |
| Position | Part no. | Description | Jumpers / setting | Driven by (clause or tag) | Why this one |   |   |   |
| Chassis | SH-410 | Controller chassis, 2-slot carrier, keyed steel cabinet | None | S5, IO-01 to IO-07 | Not the same box as Rayne because Iota has 1 scale, 2 cameras and a printer with a serial port, so 2 cards do it all. Rayne needs 4 cards and the disc writer. The smaller box saves \$410 in chassis and build. |   |   |   |
| Processor | CM-2 | Processor module, x86 quad-core, 8 GB | Secure boot ON. See section E. | R2, S1, S3 | Makes PDF/A, which CM-1 cannot. No radio, unlike CM-2W. Same module as Rayne. |   |   |   |
| Slot A | POE-2 | Ethernet card, 2 x 802.3af PoE | None | S5, IO-06, IO-07 | 2 cameras on their own powered ports, off the office network. PoE must be in slot A. |   |   |   |
| Slot B | SER-22 | Serial card, 2 x RS-232 (DB9) + 2 x isolated RS-422/485 (terminal) | COM5: mode 422, RT ON<br>COM6: mode 422, RT OFF | IO-01, IO-02, IO-05, 5.2 | The scale is 210 ft away and the display 260 ft. RS-232 stops at 50 ft, so both run on RS-422. Its 2 RS-232 ports take the label printer and leave one open. |   |   |   |
| Slot C | None | Not on SH-410 | n/a | n/a | Not needed. 2 cards cover the site. |   |   |   |
| Slot D | None | Not on SH-410 | n/a | n/a | Not needed. |   |   |   |
| DRV1 | SSD-480 | Solid-state drive, industrial, 480 GB | RAID 1 with DRV2, encrypted | R2, S2, 4.1 to 4.3 | 206 GB at year 7. A 240 GB drive would be 86% full; our limit is 70%. Iota weighs under half of Rayne's loads, so 960 GB is not needed. |   |   |   |
| DRV2 | SSD-480 | Solid-state drive, industrial, 480 GB | RAID 1 with DRV1, encrypted | 4.3 | Mirror. One drive can fail without losing a ticket or stopping the scale. |   |   |   |
| Optical bay | None | Not on SH-410 | n/a | R5 | Rayne makes the disc for all three sites. |   |   |   |
| TPM header | TPM-2 | TPM 2.0 module, plugs on carrier header | Drive key sealed | S2, S3 | Holds the drive key, so a pulled drive cannot be read. |   |   |   |
| EVT1 | INT-1 | Cabinet door switch kit, wired to event input | Door log ON | S6 | Records each door opening with date and time. |   |   |   |
| USB field | USB-LK | USB field cover, locking, 2 captive cable pass-throughs | USB1, USB2 ON<br>USB3, USB4 OFF | S4 | Covers the unused USB ports and locks in the keyboard and mouse cables. |   |   |   |
| Supply | PS-60 | Supply, 120 VAC in, 24 VDC 60 W, DIN rail | None | EG-400 sec. 8 | Needs 51 W with margin. PS-60 covers it. |   |   |   |
| C. Port assignment (every port, used or not) |   |   |   |   |   |   |   |   |
| Port | Connected to | Device tag | Signal | Port settings | Run, ft | Cable part no. | State (on / off / open) | Notes |
| COM1 | Ticket printer | IO-03 | RS-232 | 9600-8-N-1 | 12 | CBL-P25 | On | Printer's serial card is DB25F. Do not use its USB or parallel port. |
| COM2 | Moisture meter | IO-04 | RS-232 | 9600-8-N-1 | 15 | CBL-S25 | On | On-board port |
| ETH1 | Office network jack | IO-08 | Ethernet, gigabit | DHCP | 15 | Cat 6, by installer | On | Laser printer, and link to Rayne through their firewall |
| ETH2 | Nothing | n/a | Ethernet | n/a | n/a | None | Off | Off in firmware (S7) |
| USB1 | Keyboard | IO-09 | USB | n/a | 4 | Device's own cable | On | Through USB-LK gland |
| USB2 | Mouse | IO-09 | USB | n/a | 4 | Device's own cable | On | Through USB-LK gland |
| USB3 | Nothing | n/a | USB | n/a | n/a | None | Off | Off in firmware, closed by USB-LK |
| USB4 | Nothing | n/a | USB | n/a | n/a | None | Off | Off in firmware, closed by USB-LK |
| HDMI | Monitor (HP) | IO-09 | HDMI | n/a | 4 | Device's own cable | On | Existing monitor |
| EVT1 | Cabinet door switch | INT-1 | Contact | n/a | n/a | In INT-1 kit | On | Inside the cabinet |
| P1 (slot A) | Camera, front | IO-06 | Ethernet, PoE Class 2 | DHCP | 95 | Cat 6, by installer | On | Camera network only |
| P2 (slot A) | Camera, top | IO-07 | Ethernet, PoE Class 2 | DHCP | 100 | Cat 6, by installer | On | Camera network only |
| COM3 (slot B) | Label printer | IO-05 | RS-232 | 9600-8-N-1 | 18 | CBL-S25 | On | Use the printer's serial port, not USB |
| COM4 (slot B) | Nothing | Future | RS-232 | Set when used | n/a | None | Open | Kept for a probe or second meter (5.2) |
| COM5 (slot B) | Scale indicator, in the pit house | IO-01 | RS-422 | 9600-8-N-1 | 210 | 2 pairs in conduit, by installer | On | First 422 channel. RT ON: receives over 100 ft. Use the indicator's 422 terminals, not its DB9. |
| COM6 (slot B) | Outdoor display | IO-02 | RS-422, send only | 1200-7-E-1 | 260 | Pair in conduit, by installer | On | Second 422 channel. RT OFF: the display has the terminator. |
| D. Drive sizing |   |   |   |   |   |   |   |   |
| Loads, last season | Growth | MB per load | Years | Other data, GB | System, GB | Total, GB | Minimum drive, GB | Drive fitted, GB |
| 2780 | 0.15 | 7.4 | 7 | 0 | 40 | 205.605 | 293.721 | 480 |
| MB per load = 4 photos x 1.80 MB (average of the 32 test shots) + 0.2 MB ticket PDF. Growth is a flat 15% on 2025 for every year (4.2). Minimum drive = total / 70%. |   |   |   |   |   |   |   |   |
| E. Security |   |   |   |   |   |   |   |   |
| Clause | Requirement | Hardware | Firmware or image setting | Notes |   |   |   |   |
| S1 | No radio in the cabinet, even switched off | CM-2. No radio card in any slot. | None. There is no radio to turn off. | Read the module label before fitting. CM-2W is also in our stock and has Wi-Fi on the module. |   |   |   |   |
| S2 | Internal drives encrypted, AES-256, key in a TPM 2.0 | TPM-2 on TPM header. Standard SSD pair. | Drive encryption: ON (AES-256, mirrored pair)<br>Key sealed in TPM: YES | The standard image does this on any SSD, so SED drives are not needed (EG-400 sec. 5). |   |   |   |   |
| S3 | Signed software from internal drives only. Setup password. | CM-2, TPM-2 | Secure boot: ON<br>Start order: internal drives only<br>Start from USB: OFF<br>Start from disc: OFF<br>Start from network: OFF<br>Supervisor password: SET | No disc drive in this unit; set it off anyway. Record that the password is set, not the password. |   |   |   |   |
| S4 | USB for keyboard and mouse only. Spare ports off and covered. | USB-LK | USB1: ON (keyboard)<br>USB2: ON (mouse)<br>USB3: OFF<br>USB4: OFF<br>USB class: keyboard and mouse only | Keyboard and mouse cables go through the USB-LK glands. No printer is on USB. |   |   |   |   |
| S5 | Cameras on their own ports, no traffic to the office network | POE-2 in slot A | P1 and P2: ON, cameras only<br>Bridge to ETH1 / ETH2: NONE<br>Routing between network ports: OFF | The cameras are set to DHCP and cannot reach the office DHCP server. Bench check: the image must give them addresses on these ports, or set fixed ones. |   |   |   |   |
| S6 | Cabinet locks. Door opening recorded. | Keyed door (chassis), INT-1 on EVT1 | EVT1: ON<br>Door log: ON, open and close with date and time | Open and close the door on the bench and check the log entries. |   |   |   |   |
| S7 | Network ports not in use turned off | None | ETH1: ON<br>ETH2: OFF<br>P1 and P2: ON (all in use) | ETH2 is the only unused network port. |   |   |   |   |
| F. Supply check |   |   |   |   |   |   |   |   |

… (26 more rows in the original file)

**Sheet: Gueydan**

| Pinhook Instrument &amp; Computer, LLC    CF-12 Configuration Sheet |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| One sheet per controller. Add rows where needed. |   |   |   |   |   |   |   |   |
| Job no. | 2603 |   | Customer | Coteau Prairie Growers Cooperative, Inc. |   | Site | Gueydan |   |
| Configured by | Jordan |   | Date | 2026-03-17 |   | Rev | A |   |
| A. Reports and outputs |   |   |   |   |   |   |   |   |
| Ref | Output | Form or media | Device | Device tag | Controller port | Notes |   |   |
| R1 | Scale ticket | Form CPG-14, 8.5 x 5.5 in, 3-part carbonless, tractor feed | Oki ML320 impact printer | GU-03 | LPT1 | All 3 parts in one pass. Ribbon is dry; co-op to fit a new one. Moisture is typed in: meter GU-04 has no port. |   |   |
| R2 | Archive copy of every ticket, with 4 truck photos | PDF/A file and 4 JPEGs on the internal drives | DRV1 and DRV2, mirrored | Internal | Internal | Photos come in on P1 and P2 and stay here. Ticket PDFs also go to Rayne nightly. |   |   |
| R3 | Daily position report | Letter page, plain paper, printed at Rayne | Office laser printer at Rayne | On network, by GU-07 | ETH1 | No office printer at Gueydan. Goes out through the co-op router. |   |   |
| R4 | Sample-bag label | Made at Rayne | None at this site | n/a | n/a | Gueydan samples are labeled at Rayne. |   |   |
| R5 | Examiner's monthly disc | Made at Rayne | None at this site | n/a | n/a | No disc writer here. Leave the optical bay empty. |   |   |
| R6 | Accounting file | CSV by SFTP, nightly | Accounting server at Rayne | On network, by GU-07 | ETH1 | Also send the ticket PDFs and the daily report to Rayne each night. Rayne needs both for R5. |   |   |
| R7 | Live weight | Outdoor display | Older 20 mA display | GU-02 | Slot B, CH1 | Weight from GU-01 (COM1). |   |   |
| B. Modules fitted |   |   |   |   |   |   |   |   |
| Position | Part no. | Description | Jumpers / setting | Driven by (clause or tag) | Why this one |   |   |   |
| Chassis | SH-420 | Controller chassis, 4-slot carrier, optical bay, keyed steel cabinet | None | S5, GU-02, GU-03, GU-05, GU-06 | One scale like Iota, but 3 cards: the display is 20 mA and the printer is parallel only, and no one card does both. The SH-410 has 2 slots. |   |   |   |
| Processor | CM-2 | Processor module, x86 quad-core, 8 GB | Secure boot ON. See section E. | R2, S1, S3 | CM-1 would handle one scale but cannot make PDF/A. No radio, unlike CM-2W. |   |   |   |
| Slot A | POE-2 | Ethernet card, 2 x 802.3af PoE | None | S5, GU-05, GU-06 | 2 cameras on their own powered ports, off the office network. PoE must be in slot A. |   |   |   |
| Slot B | CL-2 | Current loop card, 2 x 20 mA (terminal), active/passive by jumper | CH1: ACT<br>CH2: ACT (not used) | R7, GU-02 | The display is a passive 20 mA loop, so the card sources the current. |   |   |   |
| Slot C | PAR-1 | Parallel card, 1 x IEEE 1284 (DB25F) | None | R1, GU-03, 5.1 | Printer is parallel only. Replacing it to use the 2-slot box would cost at least \$132 more and take the last serial port. Must be slot C or D. |   |   |   |
| Slot D | Empty | Open slot | None | None | Nothing needed here. |   |   |   |
| DRV1 | SSD-240 | Solid-state drive, industrial, 240 GB | RAID 1 with DRV2, encrypted | R2, S2, 4.1 to 4.3 | 118 GB at year 7, 49% of the smallest drive on the list. |   |   |   |
| DRV2 | SSD-240 | Solid-state drive, industrial, 240 GB | RAID 1 with DRV1, encrypted | 4.3 | Mirror. One drive can fail without losing a ticket or stopping the scale. |   |   |   |
| Optical bay | Empty | No writer fitted | None | R5 | Rayne makes the disc for all three sites. |   |   |   |
| TPM header | TPM-2 | TPM 2.0 module, plugs on carrier header | Drive key sealed | S2, S3 | Holds the drive key, so a pulled drive cannot be read. |   |   |   |
| EVT1 | INT-1 | Cabinet door switch kit, wired to event input | Door log ON | S6 | Records each door opening with date and time. |   |   |   |
| USB field | USB-LK | USB field cover, locking, 2 captive cable pass-throughs | USB1, USB2 ON<br>USB3, USB4 OFF | S4 | Covers the unused USB ports and locks in the keyboard and mouse cables. |   |   |   |
| Supply | PS-60 | Supply, 120 VAC in, 24 VDC 60 W, DIN rail | None | EG-400 sec. 8 | Needs 58.75 W with margin, so PS-60 covers it. Only 1 W more can be added before it needs a PS-120, so check this before using slot D. |   |   |   |
| C. Port assignment (every port, used or not) |   |   |   |   |   |   |   |   |
| Port | Connected to | Device tag | Signal | Port settings | Run, ft | Cable part no. | State (on / off / open) | Notes |
| COM1 | Scale indicator | GU-01 | RS-232 | 9600-8-N-1 | 14 | CBL-S25 | On | Cardinal |
| COM2 | Nothing | Future | RS-232 | Set when used | n/a | None | Open | Kept for a probe or second meter (5.2) |
| ETH1 | Cellular router, co-op owned | GU-07 | Ethernet, gigabit | DHCP | 8 | Cat 6, by installer | On | Office network side. Router stays on the wall, own power. |
| ETH2 | Nothing | n/a | Ethernet | n/a | n/a | None | Off | Off in firmware (S7) |
| USB1 | Keyboard | GU-08 | USB | n/a | 4 | Device's own cable | On | Through USB-LK gland |
| USB2 | Mouse | GU-08 | USB | n/a | 4 | Device's own cable | On | Through USB-LK gland |
| USB3 | Nothing | n/a | USB | n/a | n/a | None | Off | Off in firmware, closed by USB-LK |
| USB4 | Nothing | n/a | USB | n/a | n/a | None | Off | Off in firmware, closed by USB-LK |
| HDMI | Monitor (Dell) | GU-08 | HDMI | n/a | 4 | Device's own cable | On | Existing monitor |
| EVT1 | Cabinet door switch | INT-1 | Contact | n/a | n/a | In INT-1 kit | On | Inside the cabinet |
| P1 (slot A) | Camera, front | GU-05 | Ethernet, PoE Class 2 | DHCP | 60 | Cat 6, by installer | On | Camera network only |
| P2 (slot A) | Camera, top | GU-06 | Ethernet, PoE Class 2 | DHCP | 65 | Cat 6, by installer | On | Camera network only |
| CH1 (slot B) | Outdoor display | GU-02 | 20 mA loop, send only | 1200-7-E-1 | 130 | Pair in conduit, by installer | On | Jumper ACT. Match + and -. |
| CH2 (slot B) | Nothing | Future | 20 mA loop | Set when used | n/a | None | Open | Second channel on the card, spare |
| LPT1 (slot C) | Ticket printer | GU-03 | IEEE 1284 parallel | n/a | 7 | CBL-PAR10 | On | 10 ft cable maximum |
| D. Drive sizing |   |   |   |   |   |   |   |   |
| Loads, last season | Growth | MB per load | Years | Other data, GB | System, GB | Total, GB | Minimum drive, GB | Drive fitted, GB |
| 1310 | 0.15 | 7.4 | 7 | 0 | 40 | 118.037 | 168.624 | 240 |
| MB per load = 4 photos x 1.80 MB (average of the 32 test shots) + 0.2 MB ticket PDF. Growth is a flat 15% on 2025 for every year (4.2). Minimum drive = total / 70%. |   |   |   |   |   |   |   |   |
| E. Security |   |   |   |   |   |   |   |   |
| Clause | Requirement | Hardware | Firmware or image setting | Notes |   |   |   |   |
| S1 | No radio in the cabinet, even switched off | CM-2. No radio card in any slot. | None. There is no radio to turn off. | Read the module label before fitting. CM-2W is also in our stock and has Wi-Fi on the module. GU-07 cellular router stays outside the cabinet, on ETH1. |   |   |   |   |
| S2 | Internal drives encrypted, AES-256, key in a TPM 2.0 | TPM-2 on TPM header. Standard SSD pair. | Drive encryption: ON (AES-256, mirrored pair)<br>Key sealed in TPM: YES | The standard image does this on any SSD, so SED drives are not needed (EG-400 sec. 5). |   |   |   |   |
| S3 | Signed software from internal drives only. Setup password. | CM-2, TPM-2 | Secure boot: ON<br>Start order: internal drives only<br>Start from USB: OFF<br>Start from disc: OFF<br>Start from network: OFF<br>Supervisor password: SET | No disc drive in this unit; set it off anyway. Record that the password is set, not the password. |   |   |   |   |
| S4 | USB for keyboard and mouse only. Spare ports off and covered. | USB-LK | USB1: ON (keyboard)<br>USB2: ON (mouse)<br>USB3: OFF<br>USB4: OFF<br>USB class: keyboard and mouse only | Keyboard and mouse cables go through the USB-LK glands. No printer is on USB. |   |   |   |   |
| S5 | Cameras on their own ports, no traffic to the office network | POE-2 in slot A | P1 and P2: ON, cameras only<br>Bridge to ETH1 / ETH2: NONE<br>Routing between network ports: OFF | The cameras are set to DHCP and cannot reach the office DHCP server. Bench check: the image must give them addresses on these ports, or set fixed ones. |   |   |   |   |
| S6 | Cabinet locks. Door opening recorded. | Keyed door (chassis), INT-1 on EVT1 | EVT1: ON<br>Door log: ON, open and close with date and time | Open and close the door on the bench and check the log entries. |   |   |   |   |
| S7 | Network ports not in use turned off | None | ETH1: ON<br>ETH2: OFF<br>P1 and P2: ON (all in use) | ETH2 is the only unused network port. |   |   |   |   |
| F. Supply check |   |   |   |   |   |   |   |   |
| Item | Qty | W each | W |   |   |   |   |   |

… (27 more rows in the original file)

**Sheet: Rollup**

| CF-12 Job Rollup |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Job no. | 2603 |   | Customer | Coteau Prairie Growers Cooperative, Inc. |   | Date | 2026-03-17 |   |
| Parts on bench by | 2026-05-15 |   | Price list | PL-2026-03, list sell |   | Stock count | 2026-03-13 |   |
| 1. Price |   |   |   |   |   |   |   |   |
| Controller / option | Configuration in one line | Cost | Sell | Margin % | Running sell total | Customer limit | Left under limit | In quote? (Y / N) |
| Rayne | 4-slot SH-420, CM-2, PoE for 4 cameras, SER-4, CL-2, PAR-2, 2 x 960 GB mirrored, DVD-R writer, TPM 2.0, door switch, USB cover, 120 W supply, cables | 2757 | 4298 | 0.3585 | 4298 | 11400 | 7102 | Y |
| Iota | 2-slot SH-410, CM-2, PoE for 2 cameras, SER-22, 2 x 480 GB mirrored, TPM 2.0, door switch, USB cover, 60 W supply, cables | 1909 | 2975 | 0.3583 | 7273 | 11400 | 4127 | Y |
| Gueydan | 4-slot SH-420, CM-2, PoE for 2 cameras, CL-2, PAR-1, 2 x 240 GB mirrored, TPM 2.0, door switch, USB cover, 60 W supply, cables | 2110 | 3289 | 0.3585 | 10562 | 11400 | 838 | Y |
| Three controllers | Built and tested, cables included | 6776 | 10562 | 0.3585 | 10562 | 11400 | 838 | Subtotal |
| 6.2(a) Spare drives | One each SSD-240, SSD-480, SSD-960 | 461 | 709 | 0.3498 | 11271 | 11400 | 129 | Y |
| 6.2(b) Battery hold-up | 3 x BAT-24, one per controller | 474 | 735 | 0.3551 | 12006 | 11400 | -606 | N |
| 6.2(c) Spare ticket printer | 1 x PRN-IMP | 428 | 659 | 0.3505 | 12665 | 11400 | -1265 | N |
| QUOTE TOTAL | Three controllers plus 6.2(a). Before freight, sales tax and installation. | 7237 | 11271 | 0.3579 | 11271 | 11400 | 129 | Quote this figure |
| Grey rows are not in the quote; their running totals show what the job would come to if each were added in order. 6.2(b) does not fit, and 6.2(c) comes after it, so the list stops at (a). |   |   |   |   |   |   |   |   |
| 2. Parts for the job: short parts first, in order-by date; the rest from stock |   |   |   |   |   |   |   |   |
| Part no. | Description | Qty needed | On hand | To order | Lead, weeks | Order by | Source | Notes |
| CM-2 | Processor module, x86 quad-core, 8 GB | 3 | 2 | 1 | 6 | 2026-04-03 | Northgate Module | Rayne 1, Iota 1, Gueydan 1. Apr 3 is Good Friday: place it by Thu Apr 2. Order CM-2, not CM-2W. |
| SH-420 | Controller chassis, 4-slot carrier, optical bay, keyed steel cabinet | 2 | 1 | 1 | 5 | 2026-04-10 | In-house / Acadian Sheet Metal | Rayne 1, Gueydan 1. |
| CL-2 | Current loop card, 2 x 20 mA (terminal), active/passive by jumper | 2 | 1 | 1 | 4 | 2026-04-17 | Delmar Interface | Rayne 1, Gueydan 1. |
| POE-4 | Ethernet card, 4 x 802.3af PoE | 1 | 0 | 1 | 4 | 2026-04-17 | Delmar Interface | Rayne 1. |
| SSD-960 | Solid-state drive, industrial, 960 GB | 3 | 1 | 2 | 3 | 2026-04-24 | Gulf States Component | Rayne 2, spare 1, 6.2(a). |
| USB-LK | USB field cover, locking, 2 captive cable pass-throughs | 3 | 2 | 1 | 3 | 2026-04-24 | In-house / Acadian Sheet Metal | Rayne 1, Iota 1, Gueydan 1. |
| SSD-480 | Solid-state drive, industrial, 480 GB | 3 | 2 | 1 | 2 | 2026-05-01 | Gulf States Component | Iota 2, spare 1, 6.2(a). |
| SH-410 | Controller chassis, 2-slot carrier, keyed steel cabinet | 1 | 2 | 0 | 5 | From stock | In-house / Acadian Sheet Metal | Iota 1. |
| SER-4 | Serial card, 4 x RS-232 (DB9) | 1 | 3 | 0 | 3 | From stock | Delmar Interface | Rayne 1. |
| SER-22 | Serial card, 2 x RS-232 (DB9) + 2 x isolated RS-422/485 (terminal) | 1 | 1 | 0 | 3 | From stock | Delmar Interface | Iota 1. |
| PAR-1 | Parallel card, 1 x IEEE 1284 (DB25F) | 1 | 2 | 0 | 3 | From stock | Delmar Interface | Gueydan 1. |
| PAR-2 | Parallel card, 2 x IEEE 1284 (DB25F) | 1 | 1 | 0 | 3 | From stock | Delmar Interface | Rayne 1. |
| POE-2 | Ethernet card, 2 x 802.3af PoE | 2 | 2 | 0 | 4 | From stock | Delmar Interface | Iota 1, Gueydan 1. |
| SSD-240 | Solid-state drive, industrial, 240 GB | 3 | 6 | 0 | 2 | From stock | Gulf States Component | Gueydan 2, spare 1, 6.2(a). |
| ODD-DV | Optical writer, slimline SATA, CD-R/DVD-R | 1 | 2 | 0 | 2 | From stock | Gulf States Component | Rayne 1. |
| TPM-2 | TPM 2.0 module, plugs on carrier header | 3 | 5 | 0 | 2 | From stock | Northgate Module | Rayne 1, Iota 1, Gueydan 1. |
| INT-1 | Cabinet door switch kit, wired to event input | 3 | 4 | 0 | 1 | From stock | Gulf States Component | Rayne 1, Iota 1, Gueydan 1. |
| PS-60 | Supply, 120 VAC in, 24 VDC 60 W, DIN rail | 2 | 3 | 0 | 2 | From stock | Gulf States Component | Iota 1, Gueydan 1. |
| PS-120 | Supply, 120 VAC in, 24 VDC 120 W, DIN rail | 1 | 2 | 0 | 2 | From stock | Gulf States Component | Rayne 1. |
| CBL-S25 | Serial cable, DB9F to DB9M, shielded, 25 ft | 6 | 8 | 0 | 1 | From stock | Gulf States Component | Rayne 3, Iota 2, Gueydan 1. |
| CBL-S50 | Serial cable, DB9F to DB9M, shielded, 50 ft | 1 | 3 | 0 | 1 | From stock | Gulf States Component | Rayne 1. |
| CBL-P25 | Serial cable, DB9F to DB25M, shielded, 25 ft | 1 | 2 | 0 | 1 | From stock | Gulf States Component | Iota 1. |
| CBL-PAR10 | Parallel cable, DB25M to Centronics 36M, 10 ft | 3 | 4 | 0 | 2 | From stock | Gulf States Component | Rayne 2, Gueydan 1. |
| KIT-M | Mounting, gland and terminal kit, one per controller | 3 | 5 | 0 | 1 | From stock | In-house / Acadian Sheet Metal | Rayne 1, Iota 1, Gueydan 1. |
| 3. Notes |   |   |   |   |   |   |   |   |
| Subject | Note |   |   |   |   |   |   |   |
| Order dates | Order by = May 15 less the lead time on PL-2026-03. The board acts Thu Mar 26 in the evening, so CM-2 has five working days (Mar 27 to Apr 2). No slack is built in for late suppliers. |   |   |   |   |   |   |   |
| Scope | The total covers the three controllers built, loaded, burned in and tested, the cables on the site sheets and the three spare drives. Not included: installation, camera and office Cat 6, terminating the existing display and scale pairs, blank DVD-R discs, freight and tax. |   |   |   |   |   |   |   |
| Cables | The survey gives "DB9" without saying male or female. CBL-S25 and CBL-S50 are DB9F to DB9M, so each device needs a female DB9. Confirm before build: RA-01, RA-02, RA-07, RA-08, IO-04, IO-05, GU-01. |   |   |   |   |   |   |   |
| Cameras | All eight are set to DHCP on a network with no office DHCP server. EG-400 does not say whether the image hands out addresses on the PoE ports. Confirm, or set fixed addresses on the bench. |   |   |   |   |   |   |   |
| Nightly files | R6 only names ticket PDFs going to Rayne, but the R5 disc also carries all three sites' daily reports. Section A on the Iota and Gueydan sheets calls for both. |   |   |   |   |   |   |   |
