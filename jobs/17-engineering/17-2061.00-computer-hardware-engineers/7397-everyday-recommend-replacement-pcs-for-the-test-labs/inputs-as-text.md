# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LC-014\_sizing\_guide\_rev\_D.pdf

[Open the file](inputs/LC-014_sizing_guide_rev_D.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
LC-014 Rev D
Page 1
LC-014 Sizing Guide for Lab PCs
Ferris-Holt Climate Systems, Lab Computing Hardware
Revision D, effective March 2, 2026. Owner: Billy Myers
This guide sets the margins we use when we size a PC for a test station, an analyst desk or a field crew. A PC
is sized to last 5 years, at 50 working weeks a year. MB, GB and TB are decimal.
1. Margins
Item
Rule
Memory
Fit the larger of (a) 1.25 x the highest committed memory seen in the performance log and (b) the
software's recommended amount. Go to the next size the catalog offers.
Processor
Meet the software's recommended core count. If the log shows the 95th percentile of hourly average CPU
above 70%, find out what is loading the machine and say how the new one fixes it.
Disk speed
Sustained write speed of at least 1.5 x the total incoming data rate. Use the sustained figure, not burst. For
a stripe, add the drives. For a mirror, count one drive.
Disk space
Usable space of at least 1.25 x the data that has to stay on the PC. The OS drive does not count.
Drive life
Rated TBW of at least 1.25 x the data written in 5 years. For a stripe, add the drives. For a mirror, each
drive takes every write.
Temperature
Rated operating maximum at least 5 C above the highest temperature measured where the PC sits. This
applies to the drives and the UPS as well as the PC.
Network
A camera or instrument link carries no more than 90% of its line rate.
2. Drives and power protection
Any PC that records test data gets a data drive separate from the OS drive. Laptops are excepted. For a laptop,
allow 100 GB for the OS and programs and count the rest.
Mirror the data drives where a run cannot be repeated or lasts longer than 72 hours. Elsewhere a single drive or
a stripe is fine.
Fit a UPS where a run cannot be repeated, or lasts longer than 8 hours. Laptops are excepted.
3. Ports and slots
Instrument networks get their own port or ports, apart from the plant network. Every PC also keeps one port for
the plant network.
USB serial adapters are for attended use only. Anything that runs unattended gets built-in ports or a card.
Check the electrical width of a slot against the card, and check that all the cards fit at once.
4. Choosing from the catalog
Recommend the lowest-cost catalog configuration that meets every need of the station. Size for work that is
funded and dated, not for work that might come. If a step up looks worth having, price it as an option and keep it
out of the total.
Stations that do the same job get the same configuration.
Reuse displays that the group wants to keep. Cards that move over from the old PC are not bought again, but
they do need a slot.

--- page 2 of 2 ---
LC-014 Rev D
Page 2
5. Timing
The order-by date is the first day of the swap window, less the longest lead time in the station's parts list, less 2
weeks for imaging and burn-in. A station gets one order-by date for all of its parts.
Revision history
Rev
Date
Change
B
Aug 14, 2023
Drive life rule added
C
Feb 5, 2025
USB serial adapters limited to attended use
D
Mar 2, 2026
Disk speed rule changed from burst to sustained
```

## intake\_form\_responses.xlsx

[Open the file](inputs/intake_form_responses.xlsx) · Excel workbook, 11 KB

**Sheet: Responses**

| Lab PC intake form, fall 2026: responses by group |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Question | PSY | SND | CMP | LIF | AIR | DYN | ANL | FLD |
| Machines in this group | 2 (PSY-1, PSY-2), identical | 1 (SND-1) | 1 (CMP-1) | 2 (LIF-1, LIF-2), identical | 1 (AIR-1) | 1 (DYN-1) | 3 (ANL-1, ANL-2, ANL-3) | 3 (FLD-1, FLD-2, FLD-3) |
| Contact | Ingrid Hawkins<br>ingrid.hawkins@ferrisholt.com | Elijah Rose<br>elijah.rose@ferrisholt.com | Floyd Kim<br>floyd.kim@ferrisholt.com | James Graham<br>james.graham@ferrisholt.com | Lauren Lindqvist<br>lauren.lindqvist@ferrisholt.com | Jesse Boudreaux<br>jesse.boudreaux@ferrisholt.com | Victoria White<br>victoria.white@ferrisholt.com | Victoria White<br>victoria.white@ferrisholt.com |
| Form submitted | Sept 22, 2026 | Sept 24, 2026 | Sept 25, 2026 | Sept 23, 2026 | Sept 24, 2026 | Sept 21, 2026 | Sept 29, 2026 | Sept 29, 2026 |
| What the machine is for | Runs the two psychrometric rooms: capacity and efficiency rating tests on split systems and packaged units | Sound chamber: noise source maps and sound power on outdoor units and blowers | Compressor stand: high-speed cylinder pressure and vibration, run to failure | Life-test cells on the roof: outdoor units cycling around the clock | Airflow lab: laser-sheet imaging (PIV) of fans, coils and diffusers | Motor dynamometer: torque, speed and efficiency on blower and fan motors | Test data analysts: post-processing for all the labs. ANL-3 also does the modal correlation for the structures team | Field trial crew: logging rooftop units at customer sites |
| Main software | PsychroTest 6.2 | ArrayVue 5.3 | StreamDAQ HS 4.1 | LifeTrack 3.8 | FlowField PIV 7.2 | DynoMate 3.9 | MATLAB R2026a on all three. ModalCor 11 on ANL-3 | FieldLogger 2.6 |
| Instruments and how they connect | Ethernet DAQ chassis on the room's own instrument network. Two separate RS-485 Modbus loops (power analyzers; dew point and airflow) | Two front ends daisy-chained into one Ethernet port, must be a private link | PXIe digitizer chassis over a PCIe x8 cable. The host card moves over from the old PC. Chassis has its own UPS | Ethernet DAQ chassis on the cell network. Four RS-485 Modbus loops per cell | Two 10GigE cameras (10GBASE-T), each on its own port | Torque card and encoder card, both full-length 5 V PCI. Power analyzer and brake controller on RS-232, one port each. USB DAQ | None. Data comes from the test server | USB DAQ, plus one RS-485 Modbus loop to the unit controller |
| Channels or cameras | 312 per room | 76: the 64-mic array plus 12 single mics and accelerometers | 48 | 120 per cell | 2 cameras, 1920 x 1080, both recording at once | 16 on the USB DAQ | n/a | 32 |
| Sample rate | 1 Hz | 102.4 kS/s per channel | 1 MS/s per channel | 10 Hz | 480 frames/s each | 50 kS/s per channel | n/a | 2 kS/s per channel |
| Sample size as stored | 8-byte double | 24-bit in a 4-byte word | 16-bit (2 bytes) | 8-byte double | 8-bit mono, 1 byte per pixel, uncompressed | 16-bit (2 bytes) | n/a | 4-byte |
| Length of one run | Up to 36 h | 20 min | 6 h | 90 days | 90 s recording | 2 h | Scripts run 10 min to 3 h | 8 h a day |
| Runs per week | 2 per room | 50 (10 a day, 5 days) | 4 (Mon to Thu) | Continuous, back to back | 30 (10 a day, 3 days) | 15 | Daily | 5 |
| Can a run be repeated if the data is lost? | Yes, but we lose a day and a half | Yes, same day | No. The compressor is scrap afterward | No, it would cost us a quarter | Yes, within the hour | Yes, same day | Yes | Yes, next day |
| Is someone there during a run? | No, runs go overnight | Yes | Yes, mostly | No | Yes | Yes | Yes | Yes |
| How long data has to stay on the PC | 12 months | 3 weeks. Design teams come back with questions | The last 2 runs, until the server copy is checked | 2 complete runs | 1 week | 4 weeks | Working copies, up to about 2.8 TB per person at the busy times | A 3-week trip, 15 working days |
| Where the PC sits | Control room between the two rooms, under the desk | Control room, about 6 ft from the listening position | Under the bench in the stand's control booth | In the steel cabinet inside the roof penthouse. 24 VDC supply and DIN rail already there. Dusty | Operator desk in the lab, outside the laser curtain | 19 in rack at the dyno, 5U free, warm aisle | Open office, second floor | Customer roofs, in the sun, all weather |
| Highest temperature at the PC this summer (facilities logger) | 24 C (76 F) | 23 C (74 F) | 27 C (81 F) | 52 C (126 F), Aug 19 | 29 C (84 F) | 38 C (100 F) | 24 C (75 F) | 46 C (115 F) air at the roof deck, July trip |
| Displays | Two 24 in per PC, 2023, keep them | One 24 in, failing. Need one 27 in | Two 24 in, 2024, keep them | None. We walk up with a laptop or remote in | Two 27 in, 2025, keep them | One 24 in on the rack arm, keep it | All old. Two 27 in per desk please | Built in |
| UPS today | None, the old ones died | None | Old one, battery failed in July | None | None, not needed | None | None, not needed | Battery. No power on most roofs |
| Swap window (first day) | PSY-1: Jan 4, 2027<br>PSY-2: Jan 18, 2027 | Dec 21, 2026 | Feb 1, 2027 | LIF-1: Feb 15, 2027<br>LIF-2: Mar 15, 2027 | Jan 25, 2027 | Jan 11, 2027 | Jan 11, 2027 | Apr 5, 2027 |
| What bugs you about the current machine? | Ten years old. Takes 12 minutes to boot and trips over USB serial adapters dropping out overnight. | Source maps take 45 minutes because the graphics card is too old for ArrayVue 5 and it all runs on the processor. The disk only has room for about a week and a half of runs. | Wore out two data drives in three years, and lost a run with the second one. Copying a run to the server takes all evening. | Cooks itself every August. Fan filters plug up in about three weeks. | Can only run 240 frames/s. At 480 the second camera drops frames because the disk can't keep up. | It's from 2012 and nothing new has the slots for my cards. | Everything crawls when two big files are open. | Can't read the screen outside, and it's dead by lunch. One was lost to rain in May. |
| What would you like if you could have anything? | Just something that never hiccups. | Room to grow to a 128-mic array. | Never lose a run again. | Cheap desktops we can throw away each year? | A Xeon workstation, like Floyd has. | Keep the cards working until the dyno rebuild in FY29. | A big graphics card in all three. We hear MATLAB uses it. | Send data home from the roof instead of from the hotel. |

**Sheet: Current machines**

| What is out there now (asset list, September 2026) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Station | Host name | Type | Processor | Memory, GB | Graphics | Data / main drive | Year bought |
| PSY-1 | DALTL-PSY1 | Desktop | Core i5-6500, 4C | 16 | Integrated | 500 GB SATA SSD | 2016 |
| PSY-2 | DALTL-PSY2 | Desktop | Core i5-6500, 4C | 16 | Integrated | 500 GB SATA SSD | 2016 |
| SND-1 | DALTL-SND1 | Tower | Core i7-7700, 4C | 32 | Quadro P600, 2 GB | 4 TB SATA SSD | 2017 |
| CMP-1 | DALTL-CMP1 | Workstation | Xeon W-2123, 4C | 64 | Quadro P400, 2 GB | 4 TB client NVMe (third one) | 2018 |
| LIF-1 | DALTL-LIF1 | Desktop | Core i3-8100, 4C | 16 | Integrated | 1 TB SATA SSD | 2019 |
| LIF-2 | DALTL-LIF2 | Desktop | Core i3-8100, 4C | 16 | Integrated | 1 TB SATA SSD | 2019 |
| AIR-1 | DALTL-AIR1 | Tower | Core i9-9900K, 8C | 64 | Quadro RTX 4000, 8 GB | 2 x 2 TB client NVMe | 2019 |
| DYN-1 | DALTL-DYN1 | Industrial 4U | Core i5-2400, 4C | 8 | Integrated | 1 TB hard disk | 2012 |
| ANL-1 | DALTL-ANL1 | Tower | Core i7-9700, 8C | 64 | Quadro P1000, 4 GB | 2 TB NVMe | 2019 |
| ANL-2 | DALTL-ANL2 | Tower | Core i7-9700, 8C | 64 | Quadro P1000, 4 GB | 2 TB NVMe | 2019 |
| ANL-3 | DALTL-ANL3 | Workstation | Xeon W-2145, 8C | 128 | Quadro P2200, 5 GB | 2 TB NVMe | 2019 |
| FLD-1 | DALTL-FLD1 | Office laptop | Core i5-10210U, 4C | 8 | Integrated | 256 GB NVMe | 2020 |
| FLD-2 | DALTL-FLD2 | Office laptop | Core i5-10210U, 4C | 8 | Integrated | 256 GB NVMe | 2020 |
| FLD-3 | DALTL-FLD3 | Office laptop | Core i5-10210U, 4C | 8 | Integrated | 256 GB NVMe | 2021 |

## lab\_pc\_catalog\_FY27.xlsx

[Open the file](inputs/lab_pc_catalog_FY27.xlsx) · Excel workbook, 14 KB

**Sheet: Read me**

- Ferris-Holt Climate Systems - Lab PC Catalog, FY27
- Issued October 1, 2026. Prices hold through March 31, 2027.
- Supplier: Mockingbird Systems Supply, Richardson, TX. Blanket agreement FHCS-BA-2207.
- Prices are US dollars, each, before sales tax. Freight to the Dallas test center is included.
- Lead time is calendar weeks from purchase order to our dock, per line. Lines on one order can ship separately.
- Every base unit comes with a Windows 11 Enterprise license (IPC-320: Windows 11 IoT Enterprise LTSC 2024), keyboard and mouse where it applies, and a 5-year warranty.
- The M.2 drive listed as (OS) is already fitted and is in the base price. It does not use one of the open drive positions.
- Memory lines are the total fitted, not an add-on to the standard memory. The price is the difference from standard.
- Drive speeds are in MB/s. Burst is the datasheet peak. Sustained is sequential write after the cache is full, from our own bench runs at 70% fill.
- TB is decimal. TBW is rated terabytes written over the warranty.
- A shorter PCIe card works in a longer slot. Check the electrical width, not the connector.
- Questions: Billy Myers, Lab Computing Hardware, billy.myers@ferrisholt.com

**Sheet: Base units**

| Base units |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cat. no. | Model | Type | Processor | Memory, standard | Memory, max | Drive fitted | Open drive positions | PCIe / PCI slots | Network | Serial | Graphics | Power | Operating temp, C | Protection | Size (H x W x D or as noted) |
| FHD-110 | Corvane C110 | Compact desktop | Core i5-14500, 14C (6P+8E), to 5.0 GHz | 16 GB DDR5 | 64 GB | 512 GB M.2 (OS) | 1 x M.2 Gen4 x4 | 1 x16 low-profile (Gen4 x16); 1 x1 low-profile (Gen3) | 1 x 1GbE | none | UHD 770 integrated, 3 outputs | 260 W | 5 to 35 | none, fan-cooled | 11.4 x 3.7 x 11.5 in |
| FHD-210 | Corvane T210 | Tower desktop | Core i7-14700, 20C (8P+12E), to 5.4 GHz | 32 GB DDR5 | 128 GB | 512 GB M.2 (OS) | 2 x M.2 Gen4 x4; RAID 0/1 across the pair | Slot 1: x16 (Gen5 x16, double-width clear); Slot 2: x16 connector, Gen4 x4 electrical; Slot 3: x1 (Gen3) | 1 x 2.5GbE | none | UHD 770 integrated, 3 outputs | 750 W | 5 to 35 | none, fan-cooled | 14.5 x 6.8 x 16.9 in |
| FHW-410 | Corvane W410 | Workstation tower | Xeon w5-2465X, 16C/32T, to 4.7 GHz | 64 GB DDR5 ECC | 512 GB | 512 GB M.2 (OS) | 2 x M.2 Gen4 x4; 2 x U.2 front bay Gen4 x4, RAID 0/1 across the U.2 pair | 3 x16 (Gen5 x16, double-width clear); 1 x8 (Gen4 x8) | 1 x 1GbE + 1 x 10GBASE-T | none | NONE - add a graphics card | 1350 W | 5 to 35 | none, fan-cooled | 17.1 x 8.5 x 19.7 in |
| FHI-320 | Stahlmann IPC-320 | 4U rack industrial PC | Core i7-12700E, 12C (8P+4E), to 4.8 GHz | 16 GB DDR4 | 128 GB | 256 GB M.2 (OS) | 2 x 2.5 in SATA hot-swap; RAID 0/1 | 1 x16 (Gen4 x16); 1 x4 (Gen3 x4); 2 x PCI 32-bit/33 MHz 5 V, full length | 2 x 2.5GbE | 2 x RS-232/422/485 | UHD 770 integrated, 2 outputs | 500 W | 0 to 50 | filtered front intake | 19 in rack, 4U, 17.7 in deep |
| FHR-150 | Stahlmann FX-150 | Fanless box PC, wide temp | Core i7-12700TE, 12C (8P+4E), to 4.6 GHz | 16 GB DDR4 wide-temp | 64 GB | 256 GB M.2 wide-temp (OS) | 2 x 2.5 in SATA; RAID 0/1 | 1 x4 (Gen3 x4), 25 W max | 4 x 2.5GbE | 4 x RS-232/422/485, isolated | UHD 770 integrated, 2 outputs | 9-36 VDC input | -25 to 60 (with industrial SSD) | fanless, sealed, IP50 | 8.7 x 7.3 x 3.4 in, DIN or wall mount |
| FHR-80 | Stahlmann FX-80 | Fanless mini PC | Processor N97, 4C, to 3.6 GHz | 8 GB DDR5 | 16 GB | 256 GB M.2 (OS) | 1 x 2.5 in SATA | none | 2 x 1GbE | 2 x RS-232/422/485 | UHD integrated, 2 outputs | 12 VDC brick | -10 to 50 (with industrial SSD) | fanless, IP40 | 6.1 x 4.4 x 1.9 in, DIN or VESA |
| FHL-500 | Tuffline 14 Pro | Fully rugged laptop, 14 in | Core Ultra 7 165U, 12C, to 4.9 GHz | 16 GB | 64 GB | 512 GB NVMe | none | none | 1 x 1GbE, Wi-Fi 6E | none (USB) | integrated; 1,200 nit touch screen, usable with gloves | hot-swap battery: 11 h at 200 nit, 6 h at full brightness | -29 to 60 | IP66, 6 ft drop | 13.8 x 11.2 x 1.5 in, 5.3 lb |
| FHL-300 | Tuffline 14 Lite | Semi-rugged laptop, 14 in | Core Ultra 5 135U, 12C, to 4.4 GHz | 16 GB | 32 GB | 512 GB NVMe | none | none | 1 x 1GbE, Wi-Fi 6E | none (USB) | integrated; 500 nit touch screen | fixed battery: 10 h at 200 nit, 7 h at full brightness | 0 to 45 | IP53, 3 ft drop | 13.6 x 9.7 x 1.1 in, 4.0 lb |
| FHL-200 | Corvane B200 | Office laptop, 14 in | Core Ultra 5 125U, 12C, to 4.3 GHz | 16 GB | 32 GB | 512 GB NVMe | none | none | Wi-Fi 6E | none (USB) | integrated; 300 nit screen | fixed battery: 12 h at 150 nit | 5 to 35 | none | 12.3 x 8.7 x 0.7 in, 3.0 lb |

… (more columns in the original file)

**Sheet: Memory**

| Memory |   |   |   |   |   |
|---|---|---|---|---|---|
| Cat. no. | Fits | Memory fitted | Type | Lead, wks | Price |
| MEM-C32 | FHD-110 | 32 GB total (replaces standard 16 GB) | DDR5-4800 UDIMM | 2 | 235 |
| MEM-C64 | FHD-110 | 64 GB total (replaces standard 16 GB) | DDR5-4800 UDIMM | 2 | 510 |
| MEM-T64 | FHD-210 | 64 GB total (replaces standard 32 GB) | DDR5-5600 UDIMM, 2 x 32 | 2 | 430 |
| MEM-T128 | FHD-210 | 128 GB total (replaces standard 32 GB) | DDR5 UDIMM, 4 x 32, runs at 3600 | 4 | 1080 |
| MEM-W128 | FHW-410 | 128 GB total (replaces standard 64 GB) | DDR5-4800 ECC RDIMM, 4 x 32 | 5 | 960 |
| MEM-W256 | FHW-410 | 256 GB total (replaces standard 64 GB) | DDR5-4800 ECC RDIMM, 4 x 64 | 7 | 2340 |
| MEM-W512 | FHW-410 | 512 GB total (replaces standard 64 GB) | DDR5-4800 ECC RDIMM, 8 x 64 | 7 | 5280 |
| MEM-I32 | FHI-320 | 32 GB total (replaces standard 16 GB) | DDR4-3200 UDIMM | 3 | 190 |
| MEM-I64 | FHI-320 | 64 GB total (replaces standard 16 GB) | DDR4-3200 UDIMM | 3 | 395 |
| MEM-R32 | FHR-150 | 32 GB total (replaces standard 16 GB) | DDR4-3200 SO-DIMM, wide-temp | 4 | 260 |
| MEM-L32 | FHL-500, FHL-300 | 32 GB total (factory option) | LPDDR5 | 0 | 290 |

**Sheet: Drives**

| Drives |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Cat. no. | Description | Form / interface | Capacity, TB | Burst write, MB/s | Sustained write, MB/s | TBW | Operating temp, C | Lead, wks | Price |
| SSD-M1 | TLC NVMe, client | M.2 2280 Gen4 x4 | 1 | 5000 | 900 | 600 | 0 to 70 | 2 | 135 |
| SSD-M2 | TLC NVMe, client | M.2 2280 Gen4 x4 | 2 | 6600 | 1500 | 1200 | 0 to 70 | 3 | 245 |
| SSD-M4 | TLC NVMe, client | M.2 2280 Gen4 x4 | 4 | 6600 | 1700 | 2400 | 0 to 70 | 4 | 480 |
| SSD-U3 | TLC NVMe, enterprise 1 DWPD | U.2 15 mm Gen4 x4 | 3.84 | 4200 | 4000 | 7000 | 0 to 70 | 6 | 870 |
| SSD-U7 | TLC NVMe, enterprise 1 DWPD | U.2 15 mm Gen4 x4 | 7.68 | 5600 | 5500 | 14000 | 0 to 70 | 8 | 1640 |
| SSD-U15 | TLC NVMe, enterprise 1 DWPD | U.2 15 mm Gen4 x4 | 15.36 | 5600 | 5500 | 28000 | 0 to 70 | 10 | 3190 |
| SSD-S480 | TLC SATA, industrial, power-loss protected | 2.5 in SATA 6 Gb/s | 0.48 | 510 | 420 | 870 | -40 to 85 | 3 | 185 |
| SSD-S960 | TLC SATA, industrial, power-loss protected | 2.5 in SATA 6 Gb/s | 0.96 | 520 | 450 | 1750 | -40 to 85 | 3 | 310 |
| SSD-S1920 | TLC SATA, industrial, power-loss protected | 2.5 in SATA 6 Gb/s | 1.92 | 520 | 450 | 3500 | -40 to 85 | 4 | 565 |

**Sheet: Cards and adapters**

| Cards and adapters |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Cat. no. | Type | Description | Slot | Notes | Lead, wks | Price |
| GPU-04 | Graphics | NVIDIA RTX A400, 4 GB | x16 connector (x8 link), single-width, low-profile | 50 W. Display only. 4 outputs, adapters included | 2 | 175 |
| GPU-16 | Graphics | NVIDIA RTX 2000 Ada, 16 GB | x16 connector (x8 link), double-width, low-profile | 70 W, no aux power | 3 | 760 |
| GPU-20 | Graphics | NVIDIA RTX 4000 Ada, 20 GB | x16, single-width, full height | 130 W | 5 | 1480 |
| GPU-24 | Graphics | NVIDIA RTX 4500 Ada, 24 GB | x16, double-width, full height | 210 W | 5 | 2490 |
| GPU-32 | Graphics | NVIDIA RTX 5000 Ada, 32 GB | x16, double-width, full height | 250 W. FHW-410 only | 6 | 4350 |
| NIC-1 | Network | 1-port 2.5GbE, Intel I226 | x1 Gen3, both brackets |   | 2 | 68 |
| NIC-4 | Network | 4-port 1GbE, Intel I350 | x4 Gen2, both brackets |   | 2 | 235 |
| NIC-10 | Network | 2-port 10GBASE-T, Intel X550 | x4 Gen3, both brackets | Jumbo frames to 9 kB | 3 | 410 |
| SER-2 | Serial | 2-port RS-422/485, isolated 2.5 kV | x1 Gen2, both brackets |   | 2 | 215 |
| SER-U | Serial | USB to RS-485 adapter, isolated, 6 ft | USB-A | Attended use only, see LC-014 | 1 | 85 |

**Sheet: UPS, displays, laptop**

| UPS, displays and laptop accessories |   |   |   |   |   |
|---|---|---|---|---|---|
| Cat. no. | Type | Description | Notes | Lead, wks | Price |
| UPS-750 | UPS | 750 VA / 500 W line-interactive, tower | About 9 min at 250 W. 0 to 40 C | 2 | 310 |
| UPS-1500 | UPS | 1500 VA / 1350 W online, tower | About 14 min at 600 W. 0 to 40 C | 3 | 890 |
| UPS-DC | UPS | 24 VDC buffer module, 10 A, DIN rail | About 10 min at 60 W. -25 to 60 C | 4 | 345 |
| MON-24 | Display | 24 in 1920 x 1200 IPS | HDMI, DisplayPort | 1 | 185 |
| MON-27 | Display | 27 in 2560 x 1440 IPS | HDMI, DisplayPort, USB-C | 1 | 295 |
| PNL-15 | Display | 15 in industrial touch panel, 0 to 50 C | Panel mount, IP65 front | 6 | 920 |
| BAT-500 | Laptop | Second hot-swap battery for FHL-500 | Same runtime as the battery supplied | 2 | 165 |
| LTE-500 | Laptop | 4G/5G modem for FHL-500 or FHL-300 | Factory fit, add to base unit order | 0 | 270 |

## perf\_log\_2026-09-14\_to\_2026-09-27.csv

[Open the file](inputs/perf_log_2026-09-14_to_2026-09-27.csv) · CSV table, 227 KB

| hour\_start | host | station | cpu\_avg\_pct | cpu\_max\_pct | commit\_peak\_gb | phys\_mem\_gb | disk\_write\_avg\_mbps | gpu\_avg\_pct | data\_free\_gb |
|---|---|---|---|---|---|---|---|---|---|
| 2026-09-14 00:00 | DALTL-PSY1 | PSY-1 | 1.9 | 5.8 | 4.0 | 16 | 0.17 | 0.0 | 291 |
| 2026-09-14 00:00 | DALTL-PSY2 | PSY-2 | 2.6 | 6.7 | 4.2 | 16 | 0.06 | 0.0 | 305 |
| 2026-09-14 00:00 | DALTL-SND1 | SND-1 | 3.3 | 6.6 | 17.5 | 32 | 0.10 | 0.0 | 2010 |
| 2026-09-14 00:00 | DALTL-CMP1 | CMP-1 | 1.4 | 4.9 | 19.5 | 64 | 0.16 | 0.0 | 3820 |
| 2026-09-14 00:00 | DALTL-LIF1 | LIF-1 | 25.6 | 34.8 | 8.1 | 16 | 0.05 | 0.0 | 742 |
| 2026-09-14 00:00 | DALTL-LIF2 | LIF-2 | 25.6 | 37.0 | 9.0 | 16 | 0.05 | 0.0 | 718 |
| 2026-09-14 00:00 | DALTL-AIR1 | AIR-1 | 3.3 | 7.0 | 27.2 | 64 | 0.07 | 0.0 | 3600 |
| 2026-09-14 00:00 | DALTL-DYN1 | DYN-1 | 1.0 | 4.5 | 3.1 | 8 | 0.13 | 0.0 | 410 |
| 2026-09-14 00:00 | DALTL-ANL1 | ANL-1 | 2.0 | 5.4 | 40.1 | 64 | 0.03 | 0.0 | 388 |
| 2026-09-14 00:00 | DALTL-ANL2 | ANL-2 | 2.6 | 5.9 | 37.0 | 64 | 0.04 | 0.0 | 512 |
| 2026-09-14 00:00 | DALTL-ANL3 | ANL-3 | 2.8 | 6.5 | 63.2 | 128 | 0.02 | 0.0 | 297 |
| 2026-09-14 01:00 | DALTL-PSY1 | PSY-1 | 2.8 | 6.5 | 4.0 | 16 | 0.16 | 0.0 | 291 |
| 2026-09-14 01:00 | DALTL-PSY2 | PSY-2 | 3.7 | 8.5 | 4.2 | 16 | 0.15 | 0.0 | 305 |
| 2026-09-14 01:00 | DALTL-SND1 | SND-1 | 3.3 | 7.6 | 18.0 | 32 | 0.16 | 0.0 | 2010 |
| 2026-09-14 01:00 | DALTL-CMP1 | CMP-1 | 1.3 | 5.0 | 19.4 | 64 | 0.06 | 0.0 | 3820 |
| 2026-09-14 01:00 | DALTL-LIF1 | LIF-1 | 21.7 | 36.4 | 7.9 | 16 | 0.03 | 0.0 | 742 |
| 2026-09-14 01:00 | DALTL-LIF2 | LIF-2 | 21.6 | 36.5 | 8.8 | 16 | 0.03 | 0.0 | 718 |
| 2026-09-14 01:00 | DALTL-AIR1 | AIR-1 | 1.3 | 4.6 | 32.4 | 64 | 0.09 | 0.0 | 3600 |
| 2026-09-14 01:00 | DALTL-DYN1 | DYN-1 | 1.3 | 4.7 | 3.1 | 8 | 0.15 | 0.0 | 410 |
| 2026-09-14 01:00 | DALTL-ANL1 | ANL-1 | 1.7 | 4.9 | 39.7 | 64 | 0.08 | 0.0 | 388 |
| 2026-09-14 01:00 | DALTL-ANL2 | ANL-2 | 2.5 | 5.8 | 37.2 | 64 | 0.09 | 0.0 | 512 |
| 2026-09-14 01:00 | DALTL-ANL3 | ANL-3 | 3.5 | 8.1 | 72.3 | 128 | 0.11 | 0.0 | 297 |
| 2026-09-14 02:00 | DALTL-PSY1 | PSY-1 | 1.1 | 4.5 | 3.7 | 16 | 0.10 | 0.0 | 291 |
| 2026-09-14 02:00 | DALTL-PSY2 | PSY-2 | 3.7 | 8.5 | 3.7 | 16 | 0.15 | 0.0 | 305 |
| 2026-09-14 02:00 | DALTL-SND1 | SND-1 | 2.7 | 6.9 | 18.0 | 32 | 0.13 | 0.0 | 2010 |
| 2026-09-14 02:00 | DALTL-CMP1 | CMP-1 | 1.6 | 5.3 | 22.7 | 64 | 0.06 | 0.0 | 3820 |
| 2026-09-14 02:00 | DALTL-LIF1 | LIF-1 | 18.1 | 24.1 | 8.5 | 16 | 0.02 | 0.0 | 742 |
| 2026-09-14 02:00 | DALTL-LIF2 | LIF-2 | 23.5 | 33.2 | 9.1 | 16 | 0.03 | 0.0 | 718 |
| 2026-09-14 02:00 | DALTL-AIR1 | AIR-1 | 1.9 | 5.4 | 29.8 | 64 | 0.14 | 0.0 | 3600 |
| 2026-09-14 02:00 | DALTL-DYN1 | DYN-1 | 1.1 | 4.4 | 3.6 | 8 | 0.18 | 0.0 | 410 |
| 2026-09-14 02:00 | DALTL-ANL1 | ANL-1 | 3.4 | 8.2 | 38.6 | 64 | 0.18 | 0.0 | 388 |
| 2026-09-14 02:00 | DALTL-ANL2 | ANL-2 | 2.2 | 5.8 | 28.5 | 64 | 0.12 | 0.0 | 512 |
| 2026-09-14 02:00 | DALTL-ANL3 | ANL-3 | 1.8 | 5.6 | 64.8 | 128 | 0.11 | 0.0 | 297 |
| 2026-09-14 03:00 | DALTL-PSY1 | PSY-1 | 3.7 | 7.6 | 3.7 | 16 | 0.08 | 0.0 | 291 |
| 2026-09-14 03:00 | DALTL-PSY2 | PSY-2 | 2.3 | 6.1 | 4.2 | 16 | 0.06 | 0.0 | 305 |
| 2026-09-14 03:00 | DALTL-SND1 | SND-1 | 2.0 | 5.3 | 15.0 | 32 | 0.12 | 0.0 | 2010 |
| 2026-09-14 03:00 | DALTL-CMP1 | CMP-1 | 3.9 | 8.3 | 18.4 | 64 | 0.12 | 0.0 | 3820 |
| 2026-09-14 03:00 | DALTL-LIF1 | LIF-1 | 24.5 | 40.9 | 8.5 | 16 | 0.06 | 0.0 | 742 |
| 2026-09-14 03:00 | DALTL-LIF2 | LIF-2 | 20.9 | 30.8 | 8.8 | 16 | 0.02 | 0.0 | 718 |
| 2026-09-14 03:00 | DALTL-AIR1 | AIR-1 | 3.5 | 8.3 | 27.2 | 64 | 0.08 | 0.0 | 3600 |
| 2026-09-14 03:00 | DALTL-DYN1 | DYN-1 | 2.5 | 6.0 | 3.4 | 8 | 0.14 | 0.0 | 410 |
| 2026-09-14 03:00 | DALTL-ANL1 | ANL-1 | 1.7 | 5.1 | 36.0 | 64 | 0.11 | 0.0 | 388 |
| 2026-09-14 03:00 | DALTL-ANL2 | ANL-2 | 3.5 | 8.4 | 36.5 | 64 | 0.10 | 0.0 | 512 |
| 2026-09-14 03:00 | DALTL-ANL3 | ANL-3 | 3.3 | 8.0 | 73.2 | 128 | 0.11 | 0.0 | 297 |
| 2026-09-14 04:00 | DALTL-PSY1 | PSY-1 | 3.4 | 7.6 | 4.5 | 16 | 0.08 | 0.0 | 291 |
| 2026-09-14 04:00 | DALTL-PSY2 | PSY-2 | 1.5 | 5.3 | 4.0 | 16 | 0.12 | 0.0 | 305 |
| 2026-09-14 04:00 | DALTL-SND1 | SND-1 | 3.8 | 9.0 | 16.7 | 32 | 0.09 | 0.0 | 2010 |
| 2026-09-14 04:00 | DALTL-CMP1 | CMP-1 | 3.7 | 7.7 | 19.2 | 64 | 0.12 | 0.0 | 3820 |
| 2026-09-14 04:00 | DALTL-LIF1 | LIF-1 | 22.8 | 33.1 | 7.8 | 16 | 0.04 | 0.0 | 742 |
| 2026-09-14 04:00 | DALTL-LIF2 | LIF-2 | 24.6 | 40.1 | 8.4 | 16 | 0.05 | 0.0 | 718 |
| 2026-09-14 04:00 | DALTL-AIR1 | AIR-1 | 2.8 | 7.4 | 29.2 | 64 | 0.08 | 0.0 | 3600 |
| 2026-09-14 04:00 | DALTL-DYN1 | DYN-1 | 1.3 | 4.5 | 3.1 | 8 | 0.12 | 0.0 | 410 |
| 2026-09-14 04:00 | DALTL-ANL1 | ANL-1 | 3.5 | 7.8 | 35.7 | 64 | 0.02 | 0.0 | 388 |
| 2026-09-14 04:00 | DALTL-ANL2 | ANL-2 | 1.3 | 4.5 | 36.5 | 64 | 0.13 | 0.0 | 512 |
| 2026-09-14 04:00 | DALTL-ANL3 | ANL-3 | 1.4 | 5.0 | 65.9 | 128 | 0.11 | 0.0 | 297 |
| 2026-09-14 05:00 | DALTL-PSY1 | PSY-1 | 1.8 | 5.1 | 4.4 | 16 | 0.10 | 0.0 | 291 |
| 2026-09-14 05:00 | DALTL-PSY2 | PSY-2 | 3.5 | 8.3 | 4.2 | 16 | 0.09 | 0.0 | 305 |
| 2026-09-14 05:00 | DALTL-SND1 | SND-1 | 2.3 | 5.5 | 15.6 | 32 | 0.11 | 0.0 | 2010 |
| 2026-09-14 05:00 | DALTL-CMP1 | CMP-1 | 2.8 | 6.8 | 21.7 | 64 | 0.18 | 0.0 | 3820 |

… (3,521 more rows in the original file)

## software\_requirements.pdf

[Open the file](inputs/software_requirements.pdf) · PDF, 4 KB

```
Lab software requirements, September 2026
Page 1
Lab software: hardware requirements
Compiled by Lab Computing Hardware from vendor install guides and in-house release notes. Checked September 18, 2026. Use the recommended
column when sizing (LC-014). Core counts are physical cores, performance and efficiency cores together.
Software
Used by
Minimum
Recommended
Graphics
Other requirements
PsychroTest 6.2
(in-house, LabVIEW)
PSY
4 cores, 8 GB
6 cores, 16 GB
None
Core i5 or better. Atom and N-series processors
are not supported: the control loop overruns.
One network port for the DAQ chassis.
Windows 11.
ArrayVue 5.3
SND
8 cores, 32 GB
12 cores, 64 GB
NVIDIA RTX with CUDA.
Memory goes by the number of
channels in the source map:
up to 48: 8 GB
49 to 96: 16 GB
97 to 192: 24 GB
Front ends on a private network port, 1 Gb/s or
faster. Windows 11.
StreamDAQ HS 4.1
CMP
8 cores, 32 GB
12 cores, 64 GB
Any, display only
PCIe Gen3 x8 electrical slot for the PXIe host
card. ECC memory recommended for runs over
4 h. Windows 11.
LifeTrack 3.8
LIF
2 cores, 8 GB
4 cores, 16 GB
None
One network port for the DAQ chassis. Modbus
RTU on native COM ports. Windows 11.
FlowField PIV 7.2, two
cameras
AIR
8 cores, 64 GB
16 cores, 128 GB
NVIDIA RTX with CUDA, 16 GB
minimum, 20 GB recommended
for two cameras
One 10 Gb/s port per camera, jumbo frames
on, card in a slot wired PCIe Gen3 x4 or better.
Windows 11.
DynoMate 3.9
DYN
2 cores, 8 GB
4 cores, 16 GB
None
Torque card and encoder card: 32-bit PCI, 5 V.
Two native RS-232 ports. PCI driver tested on
Windows 11 IoT Enterprise LTSC 2024.
MATLAB R2026a, with
Signal Processing
Toolbox
ANL-1, -2,
-3
4 cores, 16 GB
8 cores, memory to suit
the data set
Not needed. Used only by code
written for gpuArray
Windows 11.
ModalCor 11
ANL-3
8 cores, 64 GB
12 cores, 128 GB or
more. Memory grows
with the number of
modes
Any, display only
ECC memory recommended. Windows 11.
FieldLogger 2.6
FLD
2 cores, 8 GB
4 cores, 16 GB
None
USB 3 port for the DAQ. Serial over USB is
supported. Windows 11.
```

## walkthrough\_notes.docx

[Open the file](inputs/walkthrough_notes.docx) · Word document, 38 KB

#### Lab walk-through notes

Billy Myers, Lab Computing Hardware. Walked September 28 to October 2, 2026, Dallas test center. These go with the intake forms. The forms have the numbers, this is what I saw and what people said.

##### Psych rooms (PSY), Ingrid Hawkins

- Both PCs sit under the control room desk. Cool, clean, quiet. Nothing special about the spot, and a small case would be welcome because her knees hit the old ones.

- The overnight dropouts are the USB serial adapters, like we figured. Event log on PSY-2 shows the adapter re-enumerating at 2:40 in the morning. She needs both Modbus loops on real ports.

- The DAQ chassis has been sharing the plant network port through a little desktop switch. It needs its own port.

- Breaker work on the panel next door has bumped the power twice since spring. Each time they started the rating test over.

##### Sound chamber (SND), Elijah Rose

- PC is in the control room, not in the chamber, so it doesn't have to be silent. Normal office tower noise is fine with him.

- The long wait is the source maps. ArrayVue 5 dropped support for his old graphics card, so the processor does all of it. You can see it in the log.

- He asked about the 128-mic array. It isn't in the FY27 or FY28 plan and nobody has put money on it.

- The 12 single channels get recorded with the array but they don't go into the maps.

##### Compressor stand (CMP), Floyd Kim

- The big one. 48 channels at a megasample, six hours straight, then the compressor gets cut open. If the file is gone the test is gone.

- He showed me the two dead drives. Both were bargain NVMe rated for about 600 TB of writes, and both got there in around a year and a half. He's on the third now.

- The host card for the PXIe chassis is a x8 Gen3 card, half length. It worked fine on the bench with an x8 slot and stalled in a slot wired x4.

- Facilities put a 10-gig copper drop in the booth in August. Nothing is plugged into it because the old PC only has 1-gig.

##### Life-test cells (LIF), James Graham

- Hot and filthy up there. I opened the LIF-2 cabinet and the fan filter was solid lint. The logger in that cabinet read 52 C on August 19.

- James floated buying cheap desktops and tossing them every year. I told him we'd look at it, but he also lost 61 days of a 90-day run last summer when LIF-1 shut down on heat.

- The cabinet is 16 in wide and 10 in deep inside, so no rack gear.

- The old desktops only have two serial ports, so two of the four loops are read by hand at shift change. All four need to come into the PC.

##### Airflow lab (AIR), Lauren Lindqvist

- Cameras are good for 480 and she has bought the lenses for it. The PC is what's holding her at 240. Her log is at 240, so don't read the disk numbers as what she needs.

- She processes after each recording, with the cameras idle. Memory use depends on how many image pairs are in a batch, not on frame rate, so the log is fair for memory.

- She'd like a Xeon workstation. I said it depends on what the numbers say.

##### Motor dyno (DYN), Jesse Boudreaux

- Two PCI cards, the torque card and the encoder card. The maker is gone and there's no PCIe version. The driver does run on Windows 11, Jesse tried it on a borrowed PC in June.

- Rack is in the warm aisle behind the load bank. 5U open, 24 in deep.

- The cards only have to last until the rebuild in FY29. After that the PC can go anywhere.

##### Analysts (ANL), Victoria White

- Three desks upstairs. ANL-1 and ANL-2 do the same work. ANL-3 does that plus the modal correlation, and that job is on another scale. The log shows it.

- They want big graphics cards. I sat with ANL-1 for an hour and searched the script library for gpuArray. Nothing. ModalCor doesn't use one either.

##### Field crew (FLD), Victoria White

- They carry office laptops up ladders. The screens are useless by ten in the morning and the crew works in gloves.

- They want the screen at full brightness the whole eight hours. There's usually no outlet on the roof, and the truck is a long walk.

- LTE is good at nearly all of their sites. Uploading from the roof would get the data back here the same day, and the design team has asked for that since spring. I'd include it.

- RS-485 on a USB adapter is fine here. Someone is standing over it all day.
