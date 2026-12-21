# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-08-05\_Moore\_DR8\_July\_runs.eml

[Open the file](inputs/2026-08-05_Moore_DR8_July_runs.eml) · email, 2 KB

```
From: Eric Moore <emoore@woodleyairborne.com>
To: Wanda Daniels <wdaniels@woodleyairborne.com>
Cc: Amy Estrada <aestrada@woodleyairborne.com>
Date: Wed, 05 Aug 2026 17:22:00 -0700
Subject: DR-8 July runs, quick read

Wanda,

Logs, chamber export and run sheet are all on the share. My quick read, off the top of the logs:

- Ring never went over 50% in any run, including the three-hour ones at 1500. Samantha's low pass is somewhere around 1650, so scale that up and call it 55%.
- Straight-to-disk fill averaged about 2.25 GB/s over the whole cart. Plenty over 1.2x.
- Run 7 was two hours at 50 C and 1400 without a single drop. Drives got to about 78 and didn't care. The bay never gets above 41 in their data, so heat isn't a worry.
- Run 8 I'd throw out. Same load, a degree cooler, and it dropped frames all over the place. I think C1 wasn't latched. I reseated it and it's been fine since.
- One other drop, in run 13, and that was my elbow.
- All in it's about 50 hours of recording with nothing lost that was the box's fault, so the one-per-hundred-hours thing looks fine to me.

I haven't put any of this in one place, it's just the raw files. Both recorders are free from the 12th, and the chamber is free through the end of the month except the 19th and 20th. It doesn't do altitude. Santa Susana Environmental in Chatsworth has a chamber that does and they can usually take us with a week's notice.

Eric
```

## 2026-08-06\_Hoffman\_what\_can\_move.eml

[Open the file](inputs/2026-08-06_Hoffman_what_can_move.eml) · email, 2 KB

```
From: Patricia Hoffman <phoffman@highdivideaerial.com>
To: Wanda Daniels <wdaniels@woodleyairborne.com>
Cc: Samantha Drummond <sdrummond@highdivideaerial.com>
Date: Thu, 06 Aug 2026 16:48:00 -0700
Subject: Re: DR-8 on 417HD, what can move

Hi Wanda,

Samantha and I went through this with the analysts this morning. First choice is the payload exactly as it is in her rev 4 workbook. If the recorder won't take that, these are the things we could give up, easiest first:

A. Drop both IR cameras from 14-bit to 12-bit, all legs. Nobody here would notice.
B. Run both IR cameras at 75 Hz in place of 150 on the high grid. The analysts are OK with it, but I have to put a note in every report.
C. Cut the RGB forward overlap on the low pass from 80% to 60%, so 1.2 frames a second. The mosaic people will grumble but they can work with it.
D. Switch the lidar off on the low pass. I'd have to explain that one to the agency, so last resort.

Please ask for as few of these as you can, and don't ask for one that doesn't buy us anything.

What can't move: the hyperspectral, on either leg. It's the whole reason for the new contract. IR stays at 150 Hz on the low pass because that's where they track the moving edge. Altitudes and leg times come from the agency. The grid has to be flown before the low pass. One cartridge per sortie, no landing to swap.

If we do have to give something up I need to tell the agency by the 21st, so I'd like to have your answer on our Friday call.

Thanks,
Patricia

Patricia Hoffman
Program Manager, High Divide Aerial Mapping
Redding, CA
```

## DR8\_char\_logs\_2026-07.zip

[Open the file](inputs/DR8_char_logs_2026-07.zip) · ZIP archive, 1,000 KB

```
hk/LOG_0411.csv  (169,604 bytes)
smart/R01_pre.json  (1,842 bytes)
smart/R01_post.json  (1,868 bytes)
hk/LOG_0412.csv  (238,501 bytes)
smart/R02_pre.json  (1,868 bytes)
smart/R02_post.json  (1,868 bytes)
hk/LOG_0413.csv  (287,707 bytes)
smart/R03_pre.json  (1,868 bytes)
smart/R03_post.json  (1,868 bytes)
hk/LOG_0414.csv  (87,229 bytes)
smart/R04_pre.json  (1,842 bytes)
smart/R04_post.json  (1,858 bytes)
hk/LOG_0416.csv  (284,102 bytes)
smart/R05_pre.json  (1,870 bytes)
smart/R05_post.json  (1,872 bytes)
hk/LOG_0219.csv  (190,044 bytes)
smart/R06_pre.json  (1,870 bytes)
smart/R06_post.json  (1,870 bytes)
hk/LOG_0220.csv  (171,726 bytes)
smart/R07_pre.json  (1,894 bytes)
smart/R07_post.json  (1,894 bytes)
hk/LOG_0418.csv  (110,034 bytes)
smart/R08_pre.json  (1,872 bytes)
smart/R08_post.json  (1,877 bytes)
hk/LOG_0419.csv  (254,370 bytes)
smart/R09_pre.json  (1,870 bytes)
smart/R09_post.json  (1,870 bytes)
hk/LOG_0420.csv  (709,907 bytes)
smart/R10_pre.json  (1,870 bytes)
smart/R10_post.json  (1,874 bytes)
hk/LOG_0222.csv  (257,188 bytes)
smart/R11_pre.json  (1,870 bytes)
smart/R11_post.json  (1,872 bytes)
hk/LOG_0223.csv  (475,822 bytes)
hk/LOG_0223_2.csv  (353,991 bytes)
smart/R12_pre.json  (1,872 bytes)
smart/R12_post.json  (1,874 bytes)
hk/LOG_0423.csv  (262,939 bytes)
smart/R13_pre.json  (1,877 bytes)
smart/R13_post.json  (1,877 bytes)
hk/LOG_0424.csv  (261,044 bytes)
smart/R14_pre.json  (1,874 bytes)
smart/R14_post.json  (1,874 bytes)
hk/LOG_0226.csv  (168,634 bytes)
smart/R15_pre.json  (1,894 bytes)
smart/R15_post.json  (1,894 bytes)
hk/LOG_0227.csv  (256,356 bytes)
smart/R16_pre.json  (1,874 bytes)
smart/R16_post.json  (1,874 bytes)
```

## DR8\_run\_sheet\_2026-07.xlsx

[Open the file](inputs/DR8_run_sheet_2026-07.xlsx) · Excel workbook, 8 KB

**Sheet: Runs**

| DR-8 storage characterization - bench run sheet |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| E. Moore / July 2026 / chamber TC-27, Van Nuys lab. Times are wall clock. |   |   |   |   |   |   |   |   |   |
| Run | Date | Start | Stop | DR-8 SN | Cart | Source MB/s | Chamber set C | HK log | Notes |
| R01 | 07/13/26 | 09:40 | 11:25 | 0012 | C1 | max | 25 | LOG\_0411.csv | Raw fill straight to the stripe, ring bypassed, as fast as it will go. Let it run to full. |
| R02 | 07/13/26 | 13:05 | 15:35 | 0012 | C1 | 1000 | 25 | LOG\_0412.csv |   |
| R03 | 07/14/26 | 09:15 | 12:15 | 0012 | C1 | 1200 | 35 | LOG\_0413.csv |   |
| R04 | 07/14/26 | 14:10 | 15:05 | 0012 | C2 | 1400 | 35 | LOG\_0414.csv | New cart out of the box. Short one, had to give the chamber back to production. Ring never moved. |
| R05 | 07/15/26 | 09:05 | 12:05 | 0012 | C1 | 1400 | 35 | LOG\_0416.csv |   |
| R06 | 07/15/26 | 14:00 | 16:00 | 0015 | C3 | 1200 | 45 | LOG\_0219.csv | Filled C3 end to end overnight before this. |
| R07 | 07/16/26 | 09:10 | 11:10 | 0015 | C4 | 1400 | 50 | LOG\_0220.csv | Good hot run. Not a hiccup. |
| R08 | 07/16/26 | 13:30 | 15:30 | 0012 | C1 | 1400 | 49 | LOG\_0418.csv | Kept hiccuping, lots of drops. Reseated C1 after. Suspect the cart latch. |
| R09 | 07/17/26 | 09:20 | 12:20 | 0012 | C2 | 1500 | 35 | LOG\_0419.csv | Filled C2 end to end this morning first. |
| R10 | 07/17/26 | 17:30 | 01:30 | 0012 | C2 | 1200 | 25 then 40 | LOG\_0420.csv | Over Friday night. Chamber steps up to 40 halfway. |
| R11 | 07/20/26 | 09:00 | 12:00 | 0015 | C3 | 1400 | 45 | LOG\_0222.csv |   |
| R12 | 07/20/26 | 18:00 | 03:00 | 0015 | C3 | 1000 | 35 | LOG\_0223.csv, LOG\_0223\_2.csv | Overnight. Export died partway so there are two files. |
| R13 | 07/21/26 | 10:15 | 13:15 | 0012 | C1 | 1500 | 25 | LOG\_0423.csv | Knocked the fiber on the source with my elbow a bit before noon. Plugged straight back in. |
| R14 | 07/22/26 | 09:10 | 12:10 | 0012 | C2 | 800-1400 | 40 | LOG\_0424.csv | Stepped 800/1000/1200/1400, 45 min each. |
| R15 | 07/22/26 | 14:00 | 16:00 | 0015 | C4 | 1500 | 45 | LOG\_0226.csv |   |
| R16 | 07/23/26 | 09:30 | 12:34 | 0015 | C3 | 1400 | 30 | LOG\_0227.csv | Breaker tripped about 10:50, recorder rebooted itself and carried on. |
| Source = pattern generator, frames sized like IR records (2,883,584 bytes on disk). Generator tops out at 1500 MB/s. MB = 10^6 bytes. |   |   |   |   |   |   |   |   |   |

**Sheet: Cartridges**

| Cart | Drive A (upstream) | Drive B (downstream) | Date code | Owner | Remarks |
|---|---|---|---|---|---|
| C1 | KS26150A0417 | KS26150A0422 | 2615 | Woodley lab | New for this campaign |
| C2 | KS26160A1103 | KS26160A1109 | 2616 | Woodley lab | New for this campaign |
| C3 | KS26160A1131 | KS26160A1140 | 2616 | Woodley lab | New for this campaign |
| C4 | KS25340A0088 | KS25340A0091 | 2534 | Woodley lab | Old engineering cart from 2025, seen a lot of use |
| HD-01 | KS26180B2207 | KS26180B2211 | 2618 | High Divide | Built and sealed 07/29, ships with the recorder |
| HD-02 | KS26180B2216 | KS26180B2220 | 2618 | High Divide | Built and sealed 07/29, ships with the recorder |
| HD-03 | KS26190B2225 | KS26190B2229 | 2619 | High Divide | Built and sealed 07/29, ships with the recorder |
| HD-04 | KS26190B2234 | KS26190B2238 | 2619 | High Divide | Built and sealed 07/29, ships with the recorder |

## HDA-REC-014\_revC\_recorder\_requirements.pdf

[Open the file](inputs/HDA-REC-014_revC_recorder_requirements.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
HDA-REC-014 Rev C   June 19, 2026   High Divide Aerial Mapping, Redding, California
Page 1
Airborne Recorder Requirements
Document HDA-REC-014, Revision C, June 19, 2026. Prepared by Samantha Drummond, approved by
Patricia Hoffman.
1. Purpose
This document sets the performance the data recorder must meet to be accepted on aircraft N417HD for the
fall 2026 wildfire mapping contract. Revision C adds the hyperspectral line scanner and the life and loss-rate
requirements.
2. How the recorder is used
The aircraft flies at night from Redding and from forward bases. The recorder sits in the belly pod, which is
unpressurized and takes outside air. One cartridge is used for the whole sortie. After landing, the cartridge is
offloaded at the base station, cleared from the menu and put back on the shelf for the next night. Cartridges
are never formatted in the field and the crew has no tool to do so.
The high grid is flown first and finds the hot areas. The low pass is then flown over what the grid found.
3. Conditions
Every requirement in section 4 applies in every leg of the standard sortie, at that leg's pressure altitude and
highest bay air temperature, with cartridges in the state they reach after normal field reuse. Leg data are in
the payload and sortie workbook, latest revision.
4. Performance requirements
ID
Requirement
R-01
No record is lost because the recorder could not store it.
R-02
Sustained write rate to the cartridge is at least 1.20 times the rate at which the sensors in use produce
data on disk.
R-03
Ring buffer occupancy does not exceed 75 percent of its size at any instant.
R-04
The hotter of the two drives stays at least 5 C below the temperature at which it first slows its own writes.
R-05
One standard sortie fills no more than 90 percent of the usable space on a cartridge.
R-06
Each cartridge lasts two seasons of 160 standard sorties within the drive maker's rated write endurance.
R-07
Record loss events caused by the recorder occur no more than once per 100 recording hours, shown by
test at 90 percent confidence.
A loss event is any unbroken period in which one or more records are lost. Loss caused by a sensor, a cable
or the test source is not counted against the recorder but is to be reported.
5. Requirements closed by inspection
These were closed at the June 24 review and need no further work.
ID
Requirement
Closed by
I-01
Mass not above 7.5 kg
Weighed, 6.8 kg
I-02
28 V supply per aircraft standard
Certificate on file
I-03
Cartridge change by one person in gloves in under 60 s
Demonstrated

--- page 2 of 2 ---
HDA-REC-014 Rev C   June 19, 2026   High Divide Aerial Mapping, Redding, California
Page 2
ID
Requirement
Closed by
I-04
Time stamps within 10 microseconds of GNSS
Report WAI-TR-0117
6. Evidence
For each requirement in section 4 the supplier states whether it is met, not met or not shown, with the figure
found and the basis for it. Where a requirement has been shown by calculation, the supplier says so and
says what test would confirm it.
7. Dates
Supplier position on this document: by August 14, 2026. Acceptance flight from Redding: September 14,
2026.
```

## Kettleman\_PCN-2614\_KX720I.pdf

[Open the file](inputs/Kettleman_PCN-2614_KX720I.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
Kettleman Storage, San Jose, California   PCN-2614   Issued March 27, 2026
Page 1
Product Change Notice PCN-2614
Product: KX720I industrial NVMe SSD, all capacities. Issued March 27, 2026. Contact: Crystal Richardson,
Field Applications.
What is changing
Drives with date code 2614 and later ship with firmware 2.1.4 in place of 2.0.9. Form, fit and electrical
interface are unchanged.
Item
2.0.9
2.1.4
Thermal Management Temperature 1 (TMT1)
355 K
349 K
Thermal Management Temperature 2 (TMT2)
361 K
355 K
Maximum value the host may set for TMT1 (MXTMT)
355 K
349 K
Write rate above TMT1, until composite falls 4 K below it
Up to 45% of normal
Up to 45% of normal
Write rate above TMT2
Up to 10% of normal
Up to 10% of normal
Background read scan interval
30 days
14 days
SMART vendor page 0xCA
NAND bytes written
NAND bytes written,
unchanged
Why
The NAND supplier has revised its limit for programming at high junction temperature. The lower setting
keeps data retention within JESD218.
What customers can do
Drives in stock with earlier date codes may stay on 2.0.9 or be updated. The update is one way. Firmware
2.0.9 cannot be loaded on a drive that has run 2.1.4, and cannot be loaded on date code 2614 or later.
Reference data, 7.68 TB model, unchanged
Parameter
Value
Capacity
7.68 x 1012 bytes
Sequential write, burst into pSLC
1.35 GB/s, typical
Sequential write, direct to TLC
1.15 GB/s, typical
pSLC region
Dynamic, up to one third of the free capacity
Endurance
2,800 TBW per drive, JESD219 enterprise workload
Operating composite temperature
0 to 85 C
Active power, sequential write
14 W, typical
Airflow for rated performance
400 LFM at sea level
Rates are for a single drive, 128 KiB transfers, queue depth 32, 25 C, with 400 LFM across the heat sink.
Short interruptions in host writes while data moves from pSLC to TLC are normal and are not covered by
these figures.

--- page 2 of 2 ---
Kettleman Storage, San Jose, California   PCN-2614   Issued March 27, 2026
Page 2
Schedule
Event
Date
Notice issued
March 27, 2026
First shipment with 2.1.4
April 6, 2026
Last order date for 2.0.9 stock
May 29, 2026
```

## N417HD\_payload\_and\_sortie\_rev4.xlsx

[Open the file](inputs/N417HD_payload_and_sortie_rev4.xlsx) · Excel workbook, 7 KB

**Sheet: Sensors**

| High Divide Aerial Mapping - N417HD payload for fall contract |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Rev 4, 07/28/2026, S. Drummond |   |   |   |   |   |   |
| Sensor | Type | Samples per frame or line | Bits | Max rate | Interface | Notes |
| IR-1 | MWIR cooled staring | 1280 x 1024 | 14 | 150 Hz | CoaXPress | Hot spot detection |
| IR-2 | LWIR cooled staring | 1280 x 1024 | 14 | 150 Hz | CoaXPress | Runs in step with IR-1 |
| HSI | VNIR/SWIR pushbroom | 1600 spatial x 480 bands | 16 | 160 lines/s | 10GigE | NEW for this contract. Each line is sent as one frame |
| RGB | Framing camera | 11608 x 8708, raw Bayer (one sample per pixel) | 14 | 3 fps | CoaXPress | Frame rate set by overlap |
| LDR | Waveform lidar | stream | n/a | n/a | 10GigE | 64 MB/s on disk as measured on DR-8 SN 0009 last year |
| NAV | GNSS/INS | stream | n/a | n/a | Serial | 0.3 MB/s, always on |

**Sheet: Sortie**

| Standard night sortie, single cartridge, recorder running from engine start to shutdown |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Leg | Description | Minutes | Pressure alt ft | Bay air C | IR-1 and IR-2 Hz | HSI lines/s | RGB fps | Lidar |
| 1 | Ramp, warm-up and cal | 15 | 700 | 41 | 30 | 0 | 0 | off |
| 2 | Climb and transit out | 30 | 700 to 16,500 | 38 | 30 | 0 | 0 | off |
| 3 | High grid | 110 | 16500 | 32 | 150 | 150 | 1 | on |
| 4 | Descend and reposition | 12 | 16,500 to 5,500 | 31 | 30 | 0 | 0 | off |
| 5 | Low pass over the fire edge | 24 | 5500 | 30 | 150 | 150 | 2.4 | on |
| 6 | Transit home and taxi | 25 | 5,500 to 700 | 34 | 30 | 0 | 0 | off |
| Bay air = highest reading at the recorder inlet for that leg, all 2025 flights (28), logger BL-2. Pod is unpressurized. |   |   |   |   |   |   |   |   |
| RGB rate is for 80% forward overlap on leg 5 and 60% on leg 3 at normal groundspeed. |   |   |   |   |   |   |   |   |

## WAI-ICD-0082\_revF\_DR8\_storage.docx

[Open the file](inputs/WAI-ICD-0082_revF_DR8_storage.docx) · Word document, 38 KB

#### DR-8 Recorder: Interface and Storage Description

Woodley Airborne Instruments Doc WAI-ICD-0082 Rev F July 16, 2026 A. Estrada

##### 1. What is in the box

The DR-8 takes sensor streams over CoaXPress, 10GigE and serial, queues them in a ring buffer in RAM and writes them to a removable cartridge. It weighs 6.8 kg and mounts on a standard half-ATR tray. The July application release is 3.2.0. SN 0012 was updated on the evening of July 15, SN 0015 the same night.

| Item                   | Value                                                                       |
|------------------------|-----------------------------------------------------------------------------|
| Sensor inputs          | 4 CoaXPress, 2 10GigE, 4 serial                                             |
| Ring buffer            | 16 GiB, fixed at boot                                                       |
| Cartridge              | 2 x Kettleman KX720I 7.68 TB NVMe, striped (no parity), stripe unit 256 KiB |
| Usable cartridge space | 12.99 TiB as shown by the operating system                                  |
| Host CPU               | 8 core, about 35% busy with four streams                                    |
| Supply                 | 28 V, 190 W maximum                                                         |

##### 2. Data path

Each record goes into the ring when its last byte arrives and leaves when both drives have accepted it. A stripe write completes when the slower drive completes. If the ring has no room for a whole record, that record is discarded and drop_frames goes up by one. A record that arrives damaged or incomplete is discarded at the input and counts in drop_frames as well; link_err counts errors seen by the input receiver.

The ring is shared by all streams. There is no priority between sensors, so when it is full every stream loses records.

##### 3. Record format

One record per frame. For a line scanner, one record per line. The record is laid out as follows.

| Part    | Size               | Remarks                                                                                                   |
|---------|--------------------|-----------------------------------------------------------------------------------------------------------|
| Header  | 4,096 bytes        | Time stamp, sensor ID, settings, CRC of payload                                                           |
| Payload | As sensor          | Samples deeper than 8 bits are stored one per 16-bit word, right justified, whatever the sensor bit depth |
| Pad     | 0 to 262,143 bytes | Zero fill to the next 256 KiB boundary so that records start on a stripe unit                             |

Lidar and navigation streams are blocked into 8 MiB records before they reach the ring, and the pad is negligible.

The recorder does not compress. The CPU cannot keep up with lossless coding at the rates the IR cameras run, and it was dropped from the 3.x plan.

##### 4. File system

Files are written sequentially. Clearing a cartridge from the DR-8 menu or the base station removes the directory entries and nothing else. The DR-8 does not issue Deallocate (TRIM) to the drives. A low-level NVMe format is possible from the engineering console with the cartridge on the bench.

##### 5. Housekeeping log

The housekeeping task writes one row every 2 s: time, boot count, cumulative bytes into the ring, cumulative bytes out to the stripe, ring occupancy at that instant, both drive composite temperatures, dropped frames and link errors. Counters restart at zero on boot. Bytes in counts records accepted into the ring. Housekeeping runs at the lowest priority in the system and yields to the data path.

Application 3.1.x reported bytes in KiB. From 3.2.0 the unit is the 256 KiB block. The export header says which.

##### 6. Cooling

One 60 mm fan on a fixed 12 V supply draws bay air through the cartridge slot. Air crosses drive A first, then drive B, then the power supply. Fan speed is neither controlled nor reported. The drive temperature in housekeeping is the NVMe composite temperature. There is no inlet sensor; on the bench the chamber reading is used.

Drive heating above inlet air was the design driver for the slot. The heat sinks are the standard 11 mm finned type and are a press fit in the cartridge shell, so they cannot be changed in the field.

##### 7. Connectors and controls

| Ref    | Function             | Type                            |
|--------|----------------------|---------------------------------|
| J1     | 28 V in              | MIL-DTL-38999 series III, 4 pin |
| J2-J5  | CoaXPress CXP-12     | Micro-BNC                       |
| J6, J7 | 10GBASE-SR           | LC duplex                       |
| J8     | Serial, PPS, event   | 38999 series III, 22 pin        |
| J9     | Base station offload | 25G SFP28                       |

##### 8. Revision history

| Rev | Date       | Change                       |
|-----|------------|------------------------------|
| D   | 2025-03-11 | Second 10GigE port           |
| E   | 2026-01-20 | KX720I drives replace KX700  |
| F   | 2026-07-16 | Housekeeping units for 3.2.0 |

## chamber\_TC27\_export\_2026-07.csv

[Open the file](inputs/chamber_TC27_export_2026-07.csv) · CSV table, 128 KB

| Controller: ENVIRA TC-27  S/N 27-0913  temperature only | no RH/vacuum |   |   |   |   |
|---|---|---|---|---|---|
| Export: 2026-07-24   Clock: PST fixed (UTC-08:00)   Interval: 60 s |   |   |   |   |   |
| Date | Time | SP\_C | PV\_C | Comp\_pct | Alarm |
| 07/13/2026 | 08:10:17 | 25.0 | 23.9 | 36 |   |
| 07/13/2026 | 08:11:17 | 25.0 | 24.3 | 39 |   |
| 07/13/2026 | 08:12:17 | 25.0 | 23.9 | 37 |   |
| 07/13/2026 | 08:13:17 | 25.0 | 24.1 | 37 |   |
| 07/13/2026 | 08:14:17 | 25.0 | 24.0 | 38 |   |
| 07/13/2026 | 08:15:17 | 25.0 | 24.3 | 43 |   |
| 07/13/2026 | 08:16:17 | 25.0 | 24.4 | 39 |   |
| 07/13/2026 | 08:17:17 | 25.0 | 24.2 | 46 |   |
| 07/13/2026 | 08:18:17 | 25.0 | 24.2 | 41 |   |
| 07/13/2026 | 08:19:17 | 25.0 | 24.5 | 33 |   |
| 07/13/2026 | 08:20:17 | 25.0 | 24.5 | 34 |   |
| 07/13/2026 | 08:21:17 | 25.0 | 24.7 | 36 |   |
| 07/13/2026 | 08:22:17 | 25.0 | 24.8 | 29 |   |
| 07/13/2026 | 08:23:17 | 25.0 | 24.7 | 33 |   |
| 07/13/2026 | 08:24:17 | 25.0 | 24.9 | 28 |   |
| 07/13/2026 | 08:25:17 | 25.0 | 24.8 | 37 |   |
| 07/13/2026 | 08:26:17 | 25.0 | 24.7 | 41 |   |
| 07/13/2026 | 08:27:17 | 25.0 | 25.0 | 41 |   |
| 07/13/2026 | 08:28:17 | 25.0 | 25.1 | 33 |   |
| 07/13/2026 | 08:29:17 | 25.0 | 25.0 | 36 |   |
| 07/13/2026 | 08:30:17 | 25.0 | 25.2 | 40 |   |
| 07/13/2026 | 08:31:17 | 25.0 | 25.1 | 34 |   |
| 07/13/2026 | 08:32:17 | 25.0 | 25.1 | 34 |   |
| 07/13/2026 | 08:33:17 | 25.0 | 25.2 | 36 |   |
| 07/13/2026 | 08:34:17 | 25.0 | 25.4 | 35 |   |
| 07/13/2026 | 08:35:17 | 25.0 | 25.2 | 38 |   |
| 07/13/2026 | 08:36:17 | 25.0 | 25.1 | 35 |   |
| 07/13/2026 | 08:37:17 | 25.0 | 25.2 | 40 |   |
| 07/13/2026 | 08:38:17 | 25.0 | 25.0 | 42 |   |
| 07/13/2026 | 08:39:17 | 25.0 | 25.2 | 37 |   |
| 07/13/2026 | 08:40:17 | 25.0 | 25.3 | 39 |   |
| 07/13/2026 | 08:41:17 | 25.0 | 25.3 | 37 |   |
| 07/13/2026 | 08:42:17 | 25.0 | 25.2 | 38 |   |
| 07/13/2026 | 08:43:17 | 25.0 | 25.1 | 41 |   |
| 07/13/2026 | 08:44:17 | 25.0 | 25.1 | 32 |   |
| 07/13/2026 | 08:45:17 | 25.0 | 25.4 | 36 |   |
| 07/13/2026 | 08:46:17 | 25.0 | 25.1 | 44 |   |
| 07/13/2026 | 08:47:17 | 25.0 | 25.2 | 41 |   |
| 07/13/2026 | 08:48:17 | 25.0 | 25.1 | 36 |   |
| 07/13/2026 | 08:49:17 | 25.0 | 25.0 | 29 |   |
| 07/13/2026 | 08:50:17 | 25.0 | 25.1 | 36 |   |
| 07/13/2026 | 08:51:17 | 25.0 | 25.3 | 46 |   |
| 07/13/2026 | 08:52:17 | 25.0 | 25.1 | 41 |   |
| 07/13/2026 | 08:53:17 | 25.0 | 25.1 | 36 |   |
| 07/13/2026 | 08:54:17 | 25.0 | 25.0 | 31 |   |
| 07/13/2026 | 08:55:17 | 25.0 | 25.1 | 32 |   |
| 07/13/2026 | 08:56:17 | 25.0 | 25.2 | 34 |   |
| 07/13/2026 | 08:57:17 | 25.0 | 25.4 | 37 |   |
| 07/13/2026 | 08:58:17 | 25.0 | 25.2 | 41 |   |
| 07/13/2026 | 08:59:17 | 25.0 | 25.3 | 36 |   |
| 07/13/2026 | 09:00:17 | 25.0 | 25.2 | 36 |   |
| 07/13/2026 | 09:01:17 | 25.0 | 25.3 | 40 |   |
| 07/13/2026 | 09:02:17 | 25.0 | 25.2 | 40 |   |
| 07/13/2026 | 09:03:17 | 25.0 | 25.1 | 39 |   |
| 07/13/2026 | 09:04:17 | 25.0 | 25.0 | 42 |   |
| 07/13/2026 | 09:05:17 | 25.0 | 25.2 | 37 |   |
| 07/13/2026 | 09:06:17 | 25.0 | 25.3 | 37 |   |

… (3,673 more rows in the original file)
