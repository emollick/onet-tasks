# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AXM-8\_register\_reference\_revF.pdf

[Open the file](inputs/AXM-8_register_reference_revF.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Corvane Instruments   AXM8-MRR-07 rev F
Page 1
AXM-8 Feeder Meter
Modbus register reference for host systems
Corvane Instruments  |  Document AXM8-MRR-07, revision F  |  Firmware 3.10 to 3.19
1. Reading the meter
The host reads one block of 33 holding registers, 40001 to 40033, with function code 03. The whole block is
copied at one instant, called the snapshot, so that all values in a reply belong together. Snapshots are taken
every 300 seconds while the meter has power, and the host collects each one.
Each reply carries the snapshot number and the meter clock at the snapshot:
Field
Format
Notes
SEQ
UINT16
Goes up by one with each snapshot. Held in non-volatile memory. 65535 is followed
by 0.
METER TIME
Seconds, UTC
Meter clock at the instant of the snapshot.
Meters ordered without option LP (stored load profile) keep only the latest snapshot. A snapshot that the host
did not collect before the next one was taken cannot be read later.
2. Formats
Registers are sent high byte first. Values that take two registers are sent high word first. FLOAT32 is IEEE 754
single precision.
Energy registers are in primary units and are running totals. They are non-volatile and are not cleared by a
program load, a power failure or a move to another site. UINT32 energy registers count from 0 to 999,999,999
and then start again at 0. The FLOAT32 energy values follow the same count.
3. Register map
Table 2. Holding registers
Register
Quantity
Format
Unit
40001–02
kWh delivered
FLOAT32
kWh
40003–04
kWh received
FLOAT32
kWh
40005–06
kvarh net
FLOAT32
kvarh
40007–08
kW demand, present (sliding 15 min, 5 min sub-interval)
FLOAT32
kW
40009–10
kW demand, maximum since reset
FLOAT32
kW
40011–12
kWh delivered
UINT32
kWh
40013
kWh delivered, remainder
UINT16
Wh (0–999)
40014–15
kWh received
UINT32
kWh
40016
kWh received, remainder
UINT16
Wh (0–999)
40017–18
kvarh, quadrant 1
UINT32
kvarh
40019
kvarh, quadrant 1, remainder
UINT16
varh (0–999)
40020–21
kvarh, quadrant 2
UINT32
kvarh
40022
kvarh, quadrant 2, remainder
UINT16
varh (0–999)
40023–24
kvarh, quadrant 3
UINT32
kvarh
40025
kvarh, quadrant 3, remainder
UINT16
varh (0–999)

--- page 2 of 2 ---
Corvane Instruments   AXM8-MRR-07 rev F
Page 2
Register
Quantity
Format
Unit
40026–27
kvarh, quadrant 4
UINT32
kvarh
40028
kvarh, quadrant 4, remainder
UINT16
varh (0–999)
40029
Status word (table 3)
UINT16
bits
40030
CT primary, as programmed
UINT16
A
40031
CT secondary, as programmed
UINT16
A
40032
VT primary, as programmed
UINT16
V
40033
VT secondary, as programmed
UINT16
V
Quadrants are numbered as in IEC 62053-23. Net kvarh is the sum of quadrants 1 and 2 less the sum of
quadrants 3 and 4.
4. Transformer ratios
The meter measures secondary current and voltage and scales to primary with the CT and VT ratios held in its
program. Scaling is applied as energy is accumulated. Loading a program with different ratios affects energy
accumulated from that moment and does not restate what is already in the registers. Registers 40030 to 40033
return the ratios in force at the snapshot.
5. Clock
The clock is not battery backed. After a loss of supply the meter starts at 2000-01-01 00:00:00 UTC and sets
status bit 0 until a host writes the time. Snapshots, SEQ and energy registers carry on normally while bit 0 is set.
6. Status word
Table 3. Register 40029
Bit
Meaning
Cleared
0
Clock not set since power-up
When time is written
1
Program changed since last snapshot
Next snapshot
2
Power-up since last snapshot
Next snapshot
3
Phase voltage below 85 % of nominal
When restored
4–15
Reserved, read as 0
7. Revision record
Rev
Date
Change
D
2021-06
Quadrant registers added
E
2023-02
Ratios added to block (40030 to 40033)
F
2024-09
Wording of section 5; no change to map
```

## README\_ldstmt.txt

[Open the file](inputs/README_ldstmt.txt) · text, 4 KB

```
LDSTMT - TOTALIZED LOAD DATA STATEMENT
Maintenance notes                        Metering Systems, Prairie Gate Power Company
Owner: Ama Castro                        Last edited 2026-02-03 (C. Munoz)

1. WHAT IT DOES
One statement per account per month for customers on Schedule LPS-T. The batch
runs on the first working day of the month. Stephen Bishop's group in Billing
Operations loads the LS-2 file and the bill goes out from that.

    python3 ldstmt.py --month 2026-01 --rev 0 --data <account folder> --out <out>

Each account has its own folder holding ldstmt_config.json, peak_history.csv and
the interval files. ldstmt.py is the same file for every account.

2. BATCH HOST
MTRBAT02, Windows Server 2019, Python 3.9.13. No internet access and nothing is
installed besides Python itself. The scheduler ends any statement job that has
run for 60 seconds. The January run for 4410-0827-1 took 41 seconds.

3. INPUT FILES
Recorder file    REC, DATE, TIME, CH1_KWH, CH2_KVARH, ST
                 Pulses per 15 minutes. TIME is the end of the interval, 2400 is
                 midnight at the end of DATE. Recorders are on Central Standard all
                 year and are never put forward. CH2 counts lagging kvarh only (the
                 recorder is detented). ST is blank unless the recorder flagged it.
Gateway file     rx_time, gateway, meter_sn, seq, meter_time, regs
                 One line for each reading the gateway received from an AXM-8, in
                 the order received. rx_time is the gateway clock. seq and
                 meter_time come from the meter. regs is the register block 40001
                 to 40033 in hex. Files run from one hour before the month to two
                 hours after it, or from the day the meter was set.
peak_history     month, max_demand_kw, rev
                 ldstmt adds the line for the month each time it runs.
Config           ke_wh is watt-hours (or varh) per pulse, secondary. ct and vt are
                 the nameplate ratios at the metering point. fuel is added monthly
                 by Billing Operations, as are the file names.

4. LS-2 OUTPUT
Comma separated, CR LF, no header line. Billing loads it by position and rejects
the file if a record has more or fewer fields than shown or an unknown letter.

  H  layout, account, month, rev, customer
  P  point, name, kWh, lagging kvarh, highest 15-minute kW at the point,
     count of intervals marked estimated               (one line per point)
  T  kWh, lagging kvarh, on-peak kWh, off-peak kWh
  D  Maximum Demand kW, end of that interval (prevailing), average power factor,
     80 pct of highest prior Maximum Demand, Billing Demand kW
  C  code, quantity, rate, amount                      (one line per charge)
  E  total

5. ACCOUNTS ON THE PROGRAM
  Account       Customer                         Points  Interval source   Jan 2026
  1187-0032-4   Tulsa Port Grain Terminal           2    recorder          rev 0 sent
  2291-0064-3   Osage Loop Water Authority          3    recorder, AXM-8   rev 0 sent
  3307-1142-6   Arrowhead Cold Storage              2    recorder          rev 0 sent
  4410-0827-1   Sand Springs Forge & Ring           4    recorder, AXM-8   rev 0 sent
  4416-0210-9   Redfork Tube & Conduit              2    recorder          rev 0 sent
  5120-0077-2   Broken Arrow Glass Container        5    AXM-8             rev 0 sent
  5588-0301-5   Cherokee Yards Rail Services        2    recorder          rev 0 sent
All seven move to AXM-8 by the end of June.

6. RELEASES
A release is ldstmt.py plus any config or data file that changed with it, and a
change record for Ama Castro. Copy to \\MTRBAT02\ldstmt after her approval.
4.2.0 went in on 2026-01-30 ahead of the January run. 4.1.2 is kept as
ldstmt_412.py for recorder-only accounts if it is ever needed.
```

## field\_orders\_4410-0827.pdf

[Open the file](inputs/field_orders_4410-0827.pdf) · PDF, 11 KB

```
--- page 1 of 6 ---
Meter Services   Account 4410-0827-1   Printed 02/09/26
Page 1
PRAIRIE GATE POWER COMPANY   Meter Services, Tulsa
Field order FO-26-00318
Set new meter in series, change meter of record
Account
4410-0827-1 Sand Springs Forge & Ring
Location
Substation SS-4
Metering point
01 Forge Shop
Status
COMPLETE
Technician
Roy Okafor
Date
01/12/26 to 01/14/26
Item
Entry
Existing recorder
R2207, pulse, left in service
New meter
AXM-8, S/N AX080417, no option LP
CT nameplate, seen
400:5, class 0.3, three units
VT nameplate, seen
13,800:120
Meter program loaded
FDR138-0400-5M
New meter energized
01/12/26 09:20
Register at start
12,408 kWh
Meter of record from
01/14/26 14:00
Seals
448120, 448121
Remarks
New meter wired in series with the recorder for comparison. Recorder to stay in until FO-26-00344. Volts and
phase rotation good.
All times Central, 24 hour.

--- page 2 of 6 ---
Meter Services   Account 4410-0827-1   Printed 02/09/26
Page 2
PRAIRIE GATE POWER COMPANY   Meter Services, Tulsa
Field order FO-26-00319
Set new meter in series, change meter of record
Account
4410-0827-1 Sand Springs Forge & Ring
Location
Substation SS-4
Metering point
02 Heat Treat
Status
COMPLETE
Technician
Roy Okafor
Date
01/13/26 to 01/15/26
Item
Entry
Existing recorder
R2208, pulse, left in service
New meter
AXM-8, S/N AX080422, no option LP
CT nameplate, seen
400:5, class 0.3, three units
VT nameplate, seen
13,800:120
Meter program loaded
FDR138-0300-5M
New meter energized
01/13/26 10:05
Register at start
11,967 kWh
Meter of record from
01/15/26 10:30
Seals
448124, 448125
Remarks
In series with recorder as point 01. Volts and phase rotation good. Customer capacitor bank in service on this
feeder, leaves it on over nights.
All times Central, 24 hour.

--- page 3 of 6 ---
Meter Services   Account 4410-0827-1   Printed 02/09/26
Page 3
PRAIRIE GATE POWER COMPANY   Meter Services, Tulsa
Field order FO-26-00331
Exchange meter, feeder dead
Account
4410-0827-1 Sand Springs Forge & Ring
Location
Substation SS-4
Metering point
03 Melt Shop
Status
COMPLETE
Technician
Marvin Richards
Date
01/16/26
Item
Entry
Recorder removed
R2211, last interval 10:30
New meter
AXM-8, S/N AX061093, no option LP
CT nameplate, seen
800:5, class 0.3, three units
VT nameplate, seen
13,800:120
Meter program loaded
FDR138-0800-5M
Feeder opened / closed
10:30 / 11:00
New meter energized
01/16/26 11:00
Register at start
998,742,316 kWh
Meter of record from
01/16/26 11:00
Seals
448131, 448132
Remarks
Panel too tight to run both, so done dead with the melt shop between heats. Not a new unit: came off the
Keystone interchange in December, tested good 12/18/25, registers as found.
All times Central, 24 hour.

--- page 4 of 6 ---
Meter Services   Account 4410-0827-1   Printed 02/09/26
Page 4
PRAIRIE GATE POWER COMPANY   Meter Services, Tulsa
Field order FO-26-00344
Remove recorders
Account
4410-0827-1 Sand Springs Forge & Ring
Location
Substation SS-4
Metering point
01 Forge Shop and 02 Heat Treat
Status
COMPLETE
Technician
Roy Okafor
Date
01/16/26
Item
Entry
Recorder removed
R2207, last interval 15:30
Recorder removed
R2208, last interval 16:15
Recorder left in service
R2215, point 04 Plant Aux
Disposition
R2207 and R2208 to shop, files pulled
Remarks
R2215 stays until point 04 is exchanged.
All times Central, 24 hour.

--- page 5 of 6 ---
Meter Services   Account 4410-0827-1   Printed 02/09/26
Page 5
PRAIRIE GATE POWER COMPANY   Meter Services, Tulsa
Field order FO-26-00402
Reload meter program
Account
4410-0827-1 Sand Springs Forge & Ring
Location
Substation SS-4
Metering point
02 Heat Treat
Status
COMPLETE
Technician
Marvin Richards
Date
01/28/26
Item
Entry
Meter
AXM-8, S/N AX080422
Meter program, as found
FDR138-0300-5M
Meter program, as left
FDR138-0400-5M
Time of load
01/28/26 09:50
Register before / after
Same
Seals
448125 cut, 448190 set
Remarks
Found during program audit. Meter back on line straight away, gateway seeing it. No other work.
All times Central, 24 hour.

--- page 6 of 6 ---
Meter Services   Account 4410-0827-1   Printed 02/09/26
Page 6
PRAIRIE GATE POWER COMPANY   Meter Services, Tulsa
Field order FO-26-00455
Exchange meter, feeder dead
Account
4410-0827-1 Sand Springs Forge & Ring
Location
Substation SS-4
Metering point
04 Plant Aux
Status
SCHEDULED
Technician
To be assigned
Date
Planned 02/17/26
Item
Entry
Recorder to be removed
R2215
New meter
AXM-8, S/N not yet allotted
CT nameplate
200:5 per drawing, to be confirmed on site
Meter program
FDR138-0200-5M
Meter of record from
To be entered on completion
Remarks
Customer asks for before 07:00. Needs two.
All times Central, 24 hour.
```

## gateway\_2026-01.csv.gz

[Open the file](inputs/gateway_2026-01.csv.gz) · GZ file, 540 KB

GZ file (540 KB).

## gateway\_events\_2026-01.log

[Open the file](inputs/gateway_events_2026-01.log) · log, 7 KB

```
# GW-SS4 event log, UTC
2026-01-12T14:02:11Z INFO  GW-SS4 boot fw=2.9.4 time_src=ntp backhaul=LTE
2026-01-12T15:20:02Z INFO  AX080417 first contact addr=11 fw=3.18 poll=300s
2026-01-13T00:01:18Z INFO  ntp ok offset=-0.014s stratum=2
2026-01-13T00:02:16Z INFO  AX080417 clock check ok diff=0s
2026-01-13T12:02:54Z WARN  upload ack late, batch resent (1)
2026-01-13T16:05:03Z INFO  AX080422 first contact addr=12 fw=3.18 poll=300s
2026-01-14T00:01:41Z INFO  ntp ok offset=-0.021s stratum=2
2026-01-14T00:02:36Z INFO  AX080417 clock check ok diff=0s
2026-01-14T00:02:55Z INFO  AX080422 clock check ok diff=0s
2026-01-14T21:11:10Z INFO  backhaul rssi=-92 dBm
2026-01-14T21:57:24Z INFO  enclosure temp 3 C
2026-01-15T00:01:13Z INFO  ntp ok offset=-0.013s stratum=2
2026-01-15T00:02:08Z INFO  AX080417 clock check ok diff=0s
2026-01-15T00:02:36Z INFO  AX080422 clock check ok diff=0s
2026-01-15T06:53:40Z INFO  backhaul rssi=-91 dBm
2026-01-15T19:03:44Z WARN  upload ack late, batch resent (1)
2026-01-16T00:01:30Z INFO  ntp ok offset=+0.008s stratum=2
2026-01-16T00:02:07Z INFO  AX080422 clock check ok diff=0s
2026-01-16T00:02:35Z INFO  AX080417 clock check ok diff=0s
2026-01-16T17:00:04Z INFO  AX061093 first contact addr=13 fw=3.12 poll=300s
2026-01-16T19:08:42Z INFO  backhaul rssi=-94 dBm
2026-01-17T00:01:36Z INFO  ntp ok offset=+0.038s stratum=2
2026-01-17T00:02:18Z INFO  AX080417 clock check ok diff=1s
2026-01-17T00:02:23Z INFO  AX061093 clock check ok diff=0s
2026-01-17T00:02:41Z INFO  AX080422 clock check ok diff=0s
2026-01-18T00:01:39Z INFO  ntp ok offset=+0.036s stratum=2
2026-01-18T00:02:15Z INFO  AX080422 clock check ok diff=1s
2026-01-18T00:02:26Z INFO  AX061093 clock check ok diff=0s
2026-01-18T00:02:34Z INFO  AX080417 clock check ok diff=0s
2026-01-18T12:25:13Z INFO  enclosure temp -8 C
2026-01-18T20:59:51Z WARN  upload ack late, batch resent (1)
2026-01-19T00:01:49Z INFO  ntp ok offset=-0.011s stratum=2
2026-01-19T00:02:04Z INFO  AX061093 clock check ok diff=1s
2026-01-19T00:02:17Z INFO  AX080422 clock check ok diff=1s
2026-01-19T00:02:28Z INFO  AX080417 clock check ok diff=0s
2026-01-19T13:05:32Z INFO  enclosure temp -9 C
2026-01-20T00:01:33Z INFO  ntp ok offset=+0.033s stratum=2
2026-01-20T00:02:04Z INFO  AX061093 clock check ok diff=1s
2026-01-20T00:02:37Z INFO  AX080422 clock check ok diff=0s
2026-01-20T00:02:53Z INFO  AX080417 clock check ok diff=1s
2026-01-20T13:15:06Z WARN  AX080417 no response addr=11 (retry 3/3)
2026-01-20T13:20:06Z ERROR RS-485 port A down, addr=11 unreachable
2026-01-20T14:20:06Z ERROR RS-485 port A down 60 min
2026-01-20T15:20:06Z ERROR RS-485 port A down 120 min
2026-01-20T15:22:48Z INFO  RS-485 port A up (connector reseated, R. Okafor on site)
2026-01-20T15:25:07Z INFO  AX080417 poll resumed seq=64512 last=64485
2026-01-20T15:39:52Z INFO  enclosure temp 5 C
2026-01-20T18:44:42Z INFO  backhaul rssi=-97 dBm
2026-01-21T00:01:09Z INFO  ntp ok offset=+0.029s stratum=2
2026-01-21T00:02:16Z INFO  AX061093 clock check ok diff=0s
2026-01-21T00:02:31Z INFO  AX080417 clock check ok diff=0s
2026-01-21T00:02:55Z INFO  AX080422 clock check ok diff=0s
2026-01-21T03:28:36Z WARN  upload ack late, batch resent (1)
2026-01-21T18:54:53Z INFO  backhaul rssi=-92 dBm
2026-01-21T20:25:05Z WARN  AX061093 no response addr=13 (retry 3/3)
2026-01-21T20:30:05Z WARN  AX061093 no response addr=13 (retry 3/3)
2026-01-21T20:35:05Z WARN  AX061093 no response addr=13 (retry 3/3)
2026-01-21T20:40:02Z INFO  AX061093 poll resumed seq=22422 last=22421 status=0005
2026-01-21T20:40:09Z WARN  AX061093 clock check FAILED, set request queued for 00:02
2026-01-22T00:01:16Z INFO  ntp ok offset=+0.014s stratum=2
2026-01-22T00:02:31Z INFO  AX061093 clock set, ack
2026-01-22T00:02:37Z INFO  AX080422 clock check ok diff=1s
2026-01-22T00:02:50Z INFO  AX080417 clock check ok diff=1s
2026-01-22T07:03:12Z ERROR backhaul down, storing
2026-01-22T08:05:17Z INFO  backhaul rssi=-94 dBm
2026-01-22T10:08:55Z INFO  backhaul up, 37 records stored, sending
2026-01-22T10:11:31Z WARN  no ack for stored batch, resending 37
2026-01-22T10:12:30Z INFO  stored batch acked
2026-01-23T00:01:36Z INFO  ntp ok offset=-0.018s stratum=2
2026-01-23T00:02:02Z INFO  AX080422 clock check ok diff=1s
2026-01-23T00:02:05Z INFO  AX061093 clock check ok diff=0s
2026-01-23T00:02:30Z INFO  AX080417 clock check ok diff=0s
2026-01-23T05:41:06Z INFO  backhaul rssi=-95 dBm
2026-01-23T06:52:35Z INFO  enclosure temp -7 C
2026-01-24T00:01:29Z INFO  ntp ok offset=-0.027s stratum=2
2026-01-24T00:02:19Z INFO  AX080422 clock check ok diff=1s
2026-01-24T00:02:32Z INFO  AX061093 clock check ok diff=1s
2026-01-24T00:02:43Z INFO  AX080417 clock check ok diff=1s
2026-01-24T18:44:16Z INFO  backhaul rssi=-84 dBm
2026-01-25T00:01:07Z INFO  ntp ok offset=+0.029s stratum=2
2026-01-25T00:02:13Z INFO  AX080422 clock check ok diff=0s
2026-01-25T00:02:21Z INFO  AX080417 clock check ok diff=0s
2026-01-25T00:02:24Z INFO  AX061093 clock check ok diff=1s
2026-01-26T00:01:27Z INFO  ntp ok offset=+0.000s stratum=2
2026-01-26T00:02:06Z INFO  AX061093 clock check ok diff=0s
2026-01-26T00:02:25Z INFO  AX080422 clock check ok diff=0s
2026-01-26T00:02:26Z INFO  AX080417 clock check ok diff=0s
2026-01-26T05:45:20Z INFO  backhaul rssi=-86 dBm
2026-01-27T00:01:15Z INFO  ntp ok offset=+0.033s stratum=2
2026-01-27T00:02:34Z INFO  AX080422 clock check ok diff=0s
2026-01-27T00:02:38Z INFO  AX080417 clock check ok diff=0s
2026-01-27T00:02:55Z INFO  AX061093 clock check ok diff=0s
2026-01-27T18:38:25Z INFO  backhaul rssi=-89 dBm
2026-01-28T00:01:23Z INFO  ntp ok offset=-0.035s stratum=2
2026-01-28T00:02:06Z INFO  AX061093 clock check ok diff=0s
2026-01-28T00:02:06Z INFO  AX080422 clock check ok diff=0s
2026-01-28T00:02:34Z INFO  AX080417 clock check ok diff=1s
2026-01-28T10:41:20Z INFO  enclosure temp 8 C
2026-01-28T14:47:00Z INFO  backhaul rssi=-97 dBm
2026-01-28T15:52:40Z INFO  AX080422 status=0002
2026-01-28T17:13:16Z WARN  upload ack late, batch resent (1)
2026-01-29T00:01:06Z INFO  ntp ok offset=-0.006s stratum=2
2026-01-29T00:02:03Z INFO  AX061093 clock check ok diff=0s
2026-01-29T00:02:08Z INFO  AX080417 clock check ok diff=0s
2026-01-29T00:02:25Z INFO  AX080422 clock check ok diff=0s
2026-01-30T00:01:13Z INFO  ntp ok offset=+0.003s stratum=2
2026-01-30T00:02:05Z INFO  AX080422 clock check ok diff=0s
2026-01-30T00:02:36Z INFO  AX061093 clock check ok diff=1s
2026-01-30T00:02:43Z INFO  AX080417 clock check ok diff=0s
2026-01-30T04:21:33Z INFO  backhaul rssi=-82 dBm
2026-01-30T13:47:17Z WARN  upload ack late, batch resent (1)
2026-01-31T00:01:22Z INFO  ntp ok offset=-0.002s stratum=2
2026-01-31T00:02:13Z INFO  AX080417 clock check ok diff=1s
2026-01-31T00:02:37Z INFO  AX061093 clock check ok diff=1s
2026-01-31T00:02:37Z INFO  AX080422 clock check ok diff=1s
2026-01-31T04:49:55Z WARN  upload ack late, batch resent (1)
2026-01-31T19:33:15Z INFO  backhaul rssi=-91 dBm
2026-02-01T00:01:43Z INFO  ntp ok offset=+0.040s stratum=2
2026-02-01T00:02:13Z INFO  AX061093 clock check ok diff=0s
2026-02-01T00:02:20Z INFO  AX080417 clock check ok diff=0s
2026-02-01T00:02:22Z INFO  AX080422 clock check ok diff=1s
2026-02-01T06:00:14Z INFO  enclosure temp 12 C
2026-02-01T08:00:20Z INFO  month file closed gateway_2026-01.csv 15618 records
2026-02-01T09:44:17Z WARN  upload ack late, batch resent (1)
```

## ldstmt.py

[Open the file](inputs/ldstmt.py) · Python code, 11 KB

```
#!/usr/bin/env python3
"""
ldstmt.py - Totalized Load Data Statement (layout LS-2)

Builds the monthly statement for customers on Schedule LPS-T who take service
through more than one metering point. Reads the interval files, totalizes the
points, works out the billing determinants and writes one LS-2 file.

    python3 ldstmt.py --month 2025-11 --rev 0 --data . --out ./out

Python 3.9 or later, standard library only (the batch host has no pip).
See README_ldstmt.txt for file layouts and the batch rules.

Changes
  3.0    2019-04  rewritten from the VB6 version                     (S. Vasquez)
  3.1    2020-11  LS-2 layout, part E record                         (S. Vasquez)
  4.0    2022-03  ratchet read from peak_history.csv, not keyed      (S. Vasquez)
  4.1    2023-08  lagging kvarh only, per rate schedule rev of July  (S. Vasquez)
  4.1.2  2024-02  holiday list calculated instead of typed           (S. Vasquez)
  4.2.0  2026-01  AXM-8 solid-state meters, gateway export           (C. Munoz)
"""
import argparse
import csv
import gzip
import json
import math
import os
import struct
import sys
from datetime import date, datetime, timedelta

VERSION = "4.2.0"
LAYOUT = "LS-2"
Q = timedelta(minutes=15)


class Interval:
    """One 15-minute interval. Both stamps are the END of the interval."""
    __slots__ = ("end_cst", "end_local", "kwh", "kvarh", "qual")

    def __init__(self, end_cst, end_local, kwh, kvarh, qual="A"):
        self.end_cst = end_cst        # Central Standard, all year
        self.end_local = end_local    # prevailing time, what the customer's clock says
        self.kwh = kwh
        self.kvarh = kvarh
        self.qual = qual              # A actual, E estimated


# ---------------------------------------------------------------- calendar

def nth_weekday(year, month, weekday, n):
    d = date(year, month, 1)
    d += timedelta(days=(weekday - d.weekday()) % 7)
    return d + timedelta(weeks=n - 1)


def prevailing(cst):
    """Central Standard -> prevailing Central (adds the hour in summer)."""
    start = datetime.combine(nth_weekday(cst.year, 3, 6, 2), datetime.min.time()) + timedelta(hours=2)
    stop = datetime.combine(nth_weekday(cst.year, 11, 6, 1), datetime.min.time()) + timedelta(hours=1)
    if start <= cst < stop:
        return cst + timedelta(hours=1)
    return cst


def is_holiday(d):
    if (d.month, d.day) in ((1, 1), (7, 4), (12, 25)):
        return True
    if d == nth_weekday(d.year, 9, 0, 1) or d == nth_weekday(d.year, 11, 3, 4):
        return True
    last_may = date(d.year, 5, 31)
    return d == last_may - timedelta(days=last_may.weekday())


def is_on_peak(end_local):
    """On-peak test for the interval that ENDS at end_local."""
    t = end_local - Q
    d = t.date()
    if d.weekday() >= 5 or is_holiday(d):
        return False
    h = t.hour
    if d.month in (6, 7, 8, 9):
        return 14 <= h < 20
    return 6 <= h < 10 or 17 <= h < 21


def month_window(month):
    y, m = (int(x) for x in month.split("-"))
    first = datetime(y, m, 1)
    last = datetime(y + (m == 12), m % 12 + 1, 1)
    return first, last


# ---------------------------------------------------------------- readers

def read_recorder(path, point):
    """Pulse recorder file. Stamps are interval-ending, Central Standard all year, 2400 = midnight."""
    ratio = (point["ct"][0] / point["ct"][1]) * (point["vt"][0] / point["vt"][1])
    k = point["recorder"]["ke_wh"] * ratio / 1000.0       # primary kWh (or kvarh) per pulse
    out = []
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            if row["REC"] != point["recorder"]["id"]:
                continue
            d = datetime.strptime(row["DATE"], "%m/%d/%y")
            hhmm = int(row["TIME"])
            end_cst = d + timedelta(hours=hhmm // 100, minutes=hhmm % 100)
            out.append(Interval(end_cst, prevailing(end_cst),
                                int(row["CH1_KWH"]) * k, int(row["CH2_KVARH"]) * k))
    return out


def reg_f32(regs, addr):
    """32-bit float at holding register addr (40001 is the first word of the block)."""
    i = (addr - 40001) * 4
    return struct.unpack(">f", bytes.fromhex(regs[i:i + 8]))[0]


MAX_GAP = timedelta(hours=3)        # longer than this = meter was out of service
GW_TO_CST = timedelta(hours=-6)     # gateway stamps are UTC


def read_axm(path, point):
    """AXM-8 gateway export. Registers are running totals, so each reading is
    differenced against the one before it from the same meter."""
    recs = []
    with gzip.open(path, "rt", newline="") as f:
        for row in csv.DictReader(f):
            recs.append({
                "sn": row["meter_sn"],
                "ts": datetime.strptime(row["meter_time"], "%Y-%m-%dT%H:%M:%SZ"),
                "kwh": reg_f32(row["regs"], 40001),
                "kvarh": reg_f32(row["regs"], 40005),
            })
    slots = {}
    for r in recs:
        if r["sn"] != point["meter"]["sn"]:
            continue
        # find the reading before this one
        prev = None
        for q in recs:
            if q["sn"] == r["sn"] and q["ts"] < r["ts"]:
                if prev is None or q["ts"] > prev["ts"]:
                    prev = q
        if prev is None or r["ts"] - prev["ts"] > MAX_GAP:
            continue
        dkwh = r["kwh"] - prev["kwh"]
        if dkwh < 0:
            dkwh = 0.0              # register was reset
        dkvarh = r["kvarh"] - prev["kvarh"]
        cst = r["ts"] + GW_TO_CST
        slot = cst - timedelta(minutes=cst.minute % 15, seconds=cst.second) + Q
        if slot not in slots:
            slots[slot] = Interval(slot, slot, 0.0, 0.0)
        slots[slot].kwh += dkwh
        slots[slot].kvarh += dkvarh
    return [slots[s] for s in sorted(slots)]


def load_point(point, data_dir, cfg, first, last):
    ivs = read_recorder(os.path.join(data_dir, cfg["files"]["recorder"]), point)
    meter = point.get("meter")
    if meter:
        # recorder up to the changeover date, new meter from then on
        cut = datetime.strptime(meter["from"], "%Y-%m-%d")
        if cut < last:
            ivs = [i for i in ivs if i.end_local <= cut]
            ivs += [i for i in read_axm(os.path.join(data_dir, cfg["files"]["gateway"]), point)
                    if i.end_local > cut]
    return [i for i in ivs if first < i.end_local <= last]


# ---------------------------------------------------------------- determinants

def totalize(points_ivs):
    """Coincident 15-minute totals across all points."""
    stamps = []
    for ivs in points_ivs:
        for i in ivs:
            if i.end_cst not in stamps:
                stamps.append(i.end_cst)
    stamps.sort()
    tot = []
    for s in stamps:
        t = Interval(s, None, 0.0, 0.0)
        for ivs in points_ivs:
            for i in ivs:
                if i.end_cst == s:
                    t.end_local = i.end_local
                    t.kwh += i.kwh
                    t.kvarh += i.kvarh
                    if i.qual == "E":
                        t.qual = "E"
        tot.append(t)
    return tot


def whole(x):
    return int(math.floor(x + 0.5))


def cents(x):
    return math.floor(x * 100 + 0.5) / 100.0


def read_history(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def ratchet_kw(history, pct):
    """Ratchet: pct of the highest Maximum Demand in the preceding 11 months."""
    prior = history[-11:]
    return pct * max(int(r["max_demand_kw"]) for r in prior)


def determinants(tot, history, rates):
    kwh = sum(t.kwh for t in tot)
    kvarh = sum(t.kvarh for t in tot)
    onpk = sum(t.kwh for t in tot if is_on_peak(t.end_local))
    top = max(tot, key=lambda t: t.kwh)
    max_kw = whole(top.kwh * 4)
    pf = round(kwh / math.hypot(kwh, kvarh), 3)
    floor_kw = whole(ratchet_kw(history, rates["ratchet_pct"]))
    base = max(max_kw, floor_kw)
    bill_kw = whole(base * rates["pf_base"] / pf) if pf < rates["pf_base"] else base
    return {"kwh": whole(kwh), "kvarh": whole(kvarh), "onpk": whole(onpk),
            "max_kw": max_kw, "max_at": top.end_local, "pf": pf,
            "ratchet_kw": floor_kw, "bill_kw": bill_kw}


def charges(d, rates, fuel):
    off = d["kwh"] - d["onpk"]
    return [
        ("CUST", 1, rates["customer"], cents(rates["customer"])),
        ("DMD", d["bill_kw"], rates["demand_kw"], cents(d["bill_kw"] * rates["demand_kw"])),
        ("ENON", d["onpk"], rates["energy_on"], cents(d["onpk"] * rates["energy_on"])),
        ("ENOF", off, rates["energy_off"], cents(off * rates["energy_off"])),
        ("FCA", d["kwh"], fuel, cents(d["kwh"] * fuel)),
    ]


# ---------------------------------------------------------------- output

def write_statement(path, cfg, month, rev, points_ivs, d, lines):
    with open(path, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\r\n")
        w.writerow(["H", LAYOUT, cfg["account"], month, rev, cfg["customer"]])
        for p, ivs in zip(cfg["points"], points_ivs):
            w.writerow(["P", p["id"], p["name"],
                        whole(sum(i.kwh for i in ivs)),
                        whole(sum(i.kvarh for i in ivs)),
                        whole(max(i.kwh for i in ivs) * 4),
                        sum(1 for i in ivs if i.qual == "E")])
        w.writerow(["T", d["kwh"], d["kvarh"], d["onpk"], d["kwh"] - d["onpk"]])
        w.writerow(["D", d["max_kw"], d["max_at"].strftime("%Y-%m-%d %H:%M"),
                    "%.3f" % d["pf"], d["ratchet_kw"], d["bill_kw"]])
        for code, qty, rate, amt in lines:
            w.writerow(["C", code, qty, "%.6f" % rate, "%.2f" % amt])
        w.writerow(["E", "%.2f" % sum(x[3] for x in lines)])


def post_history(path, month, max_kw, rev):
    with open(path, "a", newline="") as f:
        csv.writer(f, lineterminator="\r\n").writerow([month, max_kw, rev])


def main(argv=None):
    ap = argparse.ArgumentParser(description="Totalized load data statement")
    ap.add_argument("--month", required=True, help="YYYY-MM")
    ap.add_argument("--rev", type=int, default=0)
    ap.add_argument("--data", default=".")
    ap.add_argument("--out", default=".")
    a = ap.parse_args(argv)

    with open(os.path.join(a.data, "ldstmt_config.json")) as f:
        cfg = json.load(f)
    first, last = month_window(a.month)
    points_ivs = [load_point(p, a.data, cfg, first, last) for p in cfg["points"]]
    if not all(points_ivs):
        sys.exit("ldstmt: no interval data for %s" % a.month)

    hist_path = os.path.join(a.data, cfg["files"]["history"])
    tot = totalize(points_ivs)
    d = determinants(tot, read_history(hist_path), cfg["rates"])
    lines = charges(d, cfg["rates"], cfg["fuel"][a.month])

    os.makedirs(a.out, exist_ok=True)
    out = os.path.join(a.out, "statement_%s_rev%d.csv" % (a.month, a.rev))
    write_statement(out, cfg, a.month, a.rev, points_ivs, d, lines)
    post_history(hist_path, a.month, d["max_kw"], a.rev)
    print("%s  max %d kW  billing %d kW  total %.2f" % (out, d["max_kw"], d["bill_kw"],
                                                       sum(x[3] for x in lines)))


if __name__ == "__main__":
    main()
```

## ldstmt\_config.json

[Open the file](inputs/ldstmt_config.json) · JSON data, 1 KB

```
{
  "account": "4410-0827-1",
  "customer": "SAND SPRINGS FORGE & RING INC",
  "files": {
    "recorder": "recorder_2025-11_to_2026-01.csv",
    "gateway": "gateway_2026-01.csv.gz",
    "history": "peak_history.csv"
  },
  "points": [
    {"id": "01", "name": "FORGE SHOP",  "ct": [400, 5], "vt": [13800, 120],
     "recorder": {"id": "R2207", "ke_wh": 0.12},
     "meter": {"sn": "AX080417", "from": "2026-01-14"}},
    {"id": "02", "name": "HEAT TREAT",  "ct": [400, 5], "vt": [13800, 120],
     "recorder": {"id": "R2208", "ke_wh": 0.12},
     "meter": {"sn": "AX080422", "from": "2026-01-15"}},
    {"id": "03", "name": "MELT SHOP",   "ct": [800, 5], "vt": [13800, 120],
     "recorder": {"id": "R2211", "ke_wh": 0.12},
     "meter": {"sn": "AX061093", "from": "2026-01-16"}},
    {"id": "04", "name": "PLANT AUX",   "ct": [200, 5], "vt": [13800, 120],
     "recorder": {"id": "R2215", "ke_wh": 0.12}}
  ],
  "rates": {
    "customer": 1450.00,
    "demand_kw": 8.62,
    "energy_on": 0.02114,
    "energy_off": 0.01437,
    "ratchet_pct": 0.80,
    "pf_base": 0.95
  },
  "fuel": {
    "2025-11": 0.028415,
    "2025-12": 0.029102,
    "2026-01": 0.029860
  }
}
```

## peak\_history.csv

[Open the file](inputs/peak_history.csv) · CSV table, 1 KB

| month | max\_demand\_kw | rev |
|---|---|---|
| 2024-06 | 17204 | 0 |
| 2024-07 | 17986 | 0 |
| 2024-08 | 18141 | 0 |
| 2024-09 | 17377 | 0 |
| 2024-10 | 15902 | 0 |
| 2024-11 | 15488 | 0 |
| 2024-12 | 20655 | 0 |
| 2025-01 | 19870 | 0 |
| 2025-02 | 16120 | 0 |
| 2025-03 | 15744 | 0 |
| 2025-04 | 15391 | 0 |
| 2025-05 | 16008 | 0 |
| 2025-06 | 17533 | 0 |
| 2025-07 | 17896 | 0 |
| 2025-08 | 18212 | 0 |
| 2025-09 | 16949 | 0 |
| 2025-10 | 15823 | 0 |
| 2025-11 | 15531 | 0 |
| 2025-12 | 15507 | 0 |
| 2026-01 | 40611 | 0 |

## rate\_schedule\_LPS-T.pdf

[Open the file](inputs/rate_schedule_LPS-T.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Prairie Gate Power Company   Schedule LPS-T   Sheets 41.1 to 41.3
Page 1
PRAIRIE GATE POWER COMPANY
Tulsa, Oklahoma
SCHEDULE LPS-T
LARGE POWER SERVICE, TOTALIZED METERING
Sheet 41.1 to 41.3   Effective with bills rendered on and after August 1, 2025
1. Availability
To a Customer at one premises who takes three-phase service at 13.8 kV or above through two or more
Metering Points, with a contracted Service Capacity of 5,000 kW or more.
2. Time
All times in this Schedule are prevailing Central time. The billing month is the calendar month. Intervals are the
four quarter-hours of each clock hour.
3. Monthly rate
Charge
Rate
Customer charge
$1,450.00 per month
Demand charge
$8.62 per kW of Billing Demand
Energy, On-Peak
$0.02114 per kWh
Energy, Off-Peak
$0.01437 per kWh
Fuel cost adjustment
As filed each month, per kWh, all energy
On-Peak hours, October through May: 6:00 a.m. to 10:00 a.m. and 5:00 p.m. to 9:00 p.m., Monday through
Friday. On-Peak hours, June through September: 2:00 p.m. to 8:00 p.m., Monday through Friday. New Year's
Day, Memorial Day, Independence Day, Labor Day, Thanksgiving Day and Christmas Day are Off-Peak all
day. All other hours are Off-Peak.
4. Maximum Demand
The Maximum Demand is the highest average load in kilowatts during any 15-minute interval of the billing
month, the energy of all Metering Points being added together for the same interval before the highest is taken.
It is stated to the nearest whole kilowatt.
5. Billing Demand
(a) The Billing Demand is the greater of the Maximum Demand for the month and 80 percent of the
highest Maximum Demand in the preceding 11 billing months.
(b) Where the average power factor for the month is less than 0.950 lagging, the figure under (a) is
multiplied by 0.950 and divided by the average power factor.
(c) The average power factor is found from the total kilowatt-hours and the total lagging kilovar-hours
taken by the Customer at all Metering Points in the month, and is stated to three decimals. Leading
kilovar-hours are disregarded. They are not set against lagging kilovar-hours, nor added to them.
6. Metering and interval data
(a) Quantities are primary quantities, using the ratio of the instrument transformers installed at the
Metering Point.

--- page 2 of 2 ---
Prairie Gate Power Company   Schedule LPS-T   Sheets 41.1 to 41.3
Page 2
(b) Where a meter is exchanged, each meter is the meter of record for the period shown on the completed
field order. A reading from a meter that is not the meter of record is for comparison only.
(c) Intervals are to be made from the readings taken by the meter of record. A reading is not to be
disregarded for a defect in how it was stamped or sent if the time it was taken can be established.
(d) Where readings were not taken or cannot be recovered, and the register was read before and after, the
energy registered between is spread evenly over the time missing and each interval touched is marked
estimated. An interval in which any Metering Point is marked estimated counts toward energy but shall not
establish the Maximum Demand.
7. Corrections
A statement found to be in error is to be withdrawn and reissued for the whole of the period affected, whether
the correction favors the Customer or the Company. The reissued statement bears the next revision number.
8. Service agreement particulars
Account
Customer
Premises
Metering Points
Service
Capacity
4410-0827-1
Sand Springs Forge & Ring,
Inc.
W. Wekiwa Road plant, Sand
Springs, OK
4, at Company
substation SS-4
20,000 kW
```

## recorder\_2025-11\_to\_2026-01.csv

[Open the file](inputs/recorder_2025-11_to_2026-01.csv) · CSV table, 889 KB

| REC | DATE | TIME | CH1\_KWH | CH2\_KVARH | ST |
|---|---|---|---|---|---|
| R2207 | 10/31/25 | 2315 | 268 | 41 |   |
| R2207 | 10/31/25 | 2330 | 251 | 38 |   |
| R2207 | 10/31/25 | 2345 | 258 | 38 |   |
| R2207 | 10/31/25 | 2400 | 213 | 32 |   |
| R2207 | 11/01/25 | 0015 | 203 | 31 |   |
| R2207 | 11/01/25 | 0030 | 209 | 31 |   |
| R2207 | 11/01/25 | 0045 | 223 | 34 |   |
| R2207 | 11/01/25 | 0100 | 245 | 37 |   |
| R2207 | 11/01/25 | 0115 | 234 | 34 |   |
| R2207 | 11/01/25 | 0130 | 240 | 36 |   |
| R2207 | 11/01/25 | 0145 | 272 | 41 |   |
| R2207 | 11/01/25 | 0200 | 283 | 43 |   |
| R2207 | 11/01/25 | 0215 | 349 | 52 |   |
| R2207 | 11/01/25 | 0230 | 331 | 50 |   |
| R2207 | 11/01/25 | 0245 | 325 | 48 |   |
| R2207 | 11/01/25 | 0300 | 339 | 51 |   |
| R2207 | 11/01/25 | 0315 | 324 | 48 |   |
| R2207 | 11/01/25 | 0330 | 288 | 43 |   |
| R2207 | 11/01/25 | 0345 | 288 | 42 |   |
| R2207 | 11/01/25 | 0400 | 259 | 40 |   |
| R2207 | 11/01/25 | 0415 | 251 | 37 |   |
| R2207 | 11/01/25 | 0430 | 260 | 39 |   |
| R2207 | 11/01/25 | 0445 | 297 | 44 |   |
| R2207 | 11/01/25 | 0500 | 302 | 47 |   |
| R2207 | 11/01/25 | 0515 | 649 | 96 |   |
| R2207 | 11/01/25 | 0530 | 639 | 98 |   |
| R2207 | 11/01/25 | 0545 | 615 | 93 |   |
| R2207 | 11/01/25 | 0600 | 599 | 89 |   |
| R2207 | 11/01/25 | 0615 | 632 | 97 |   |
| R2207 | 11/01/25 | 0630 | 632 | 93 |   |
| R2207 | 11/01/25 | 0645 | 576 | 88 |   |
| R2207 | 11/01/25 | 0700 | 523 | 79 |   |
| R2207 | 11/01/25 | 0715 | 602 | 91 |   |
| R2207 | 11/01/25 | 0730 | 584 | 88 |   |
| R2207 | 11/01/25 | 0745 | 639 | 95 |   |
| R2207 | 11/01/25 | 0800 | 622 | 93 |   |
| R2207 | 11/01/25 | 0815 | 602 | 92 |   |
| R2207 | 11/01/25 | 0830 | 584 | 88 |   |
| R2207 | 11/01/25 | 0845 | 578 | 88 |   |
| R2207 | 11/01/25 | 0900 | 539 | 81 |   |
| R2207 | 11/01/25 | 0915 | 572 | 85 |   |
| R2207 | 11/01/25 | 0930 | 574 | 85 |   |
| R2207 | 11/01/25 | 0945 | 629 | 94 |   |
| R2207 | 11/01/25 | 1000 | 586 | 88 |   |
| R2207 | 11/01/25 | 1015 | 592 | 89 |   |
| R2207 | 11/01/25 | 1030 | 556 | 82 |   |
| R2207 | 11/01/25 | 1045 | 502 | 76 |   |
| R2207 | 11/01/25 | 1100 | 457 | 69 |   |
| R2207 | 11/01/25 | 1115 | 445 | 67 |   |
| R2207 | 11/01/25 | 1130 | 487 | 72 |   |
| R2207 | 11/01/25 | 1145 | 471 | 72 |   |
| R2207 | 11/01/25 | 1200 | 457 | 69 |   |
| R2207 | 11/01/25 | 1215 | 467 | 69 |   |
| R2207 | 11/01/25 | 1230 | 487 | 73 |   |
| R2207 | 11/01/25 | 1245 | 520 | 77 |   |
| R2207 | 11/01/25 | 1300 | 561 | 82 |   |
| R2207 | 11/01/25 | 1315 | 540 | 82 |   |
| R2207 | 11/01/25 | 1330 | 520 | 78 |   |
| R2207 | 11/01/25 | 1345 | 210 | 32 |   |

… (30,846 more rows in the original file)

## statement\_2025-11\_rev0.csv

[Open the file](inputs/statement_2025-11_rev0.csv) · CSV table, 1 KB

| H | LS-2 | 4410-0827-1 | 2025-11 | 0 | SAND SPRINGS FORGE &amp; RING INC |   |
|---|---|---|---|---|---|---|
| P | 01 | FORGE SHOP | 1711567 | 637223 | 4597 | 0 |
| P | 02 | HEAT TREAT | 1831070 | 279751 | 3308 | 0 |
| P | 03 | MELT SHOP | 3646296 | 1659241 | 8019 | 0 |
| P | 04 | PLANT AUX | 581814 | 279191 | 1082 | 0 |
| T | 7770746 | 2855407 | 1899995 | 5870751 |   |   |
| D | 15531 | 2025-11-14 08:30 | 0.939 | 16524 | 16718 |   |
| C | CUST | 1 | 1450.000000 | 1450.00 |   |   |
| C | DMD | 16718 | 8.620000 | 144109.16 |   |   |
| C | ENON | 1899995 | 0.021140 | 40165.89 |   |   |
| C | ENOF | 5870751 | 0.014370 | 84362.69 |   |   |
| C | FCA | 7770746 | 0.028415 | 220805.75 |   |   |
| E | 490893.49 |   |   |   |   |   |

## statement\_2026-01\_rev0.csv

[Open the file](inputs/statement_2026-01_rev0.csv) · CSV table, 1 KB

| H | LS-2 | 4410-0827-1 | 2026-01 | 0 | SAND SPRINGS FORGE &amp; RING INC |   |
|---|---|---|---|---|---|---|
| P | 01 | FORGE SHOP | 1836765 | 700214 | 36941 | 0 |
| P | 02 | HEAT TREAT | 1694003 | 43536 | 3958 | 0 |
| P | 03 | MELT SHOP | 3697892 | 1682757 | 10240 | 0 |
| P | 04 | PLANT AUX | 608383 | 292046 | 1119 | 0 |
| T | 7837044 | 2718553 | 2018268 | 5818776 |   |   |
| D | 40611 | 2026-01-20 09:30 | 0.945 | 14570 | 40826 |   |
| C | CUST | 1 | 1450.000000 | 1450.00 |   |   |
| C | DMD | 40826 | 8.620000 | 351920.12 |   |   |
| C | ENON | 2018268 | 0.021140 | 42666.19 |   |   |
| C | ENOF | 5818776 | 0.014370 | 83615.81 |   |   |
| C | FCA | 7837044 | 0.029860 | 234014.13 |   |   |
| E | 713666.25 |   |   |   |   |   |
