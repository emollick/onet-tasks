# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GR-350\_firmware\_5.2.0\_release\_notes.pdf

[Open the file](inputs/GR-350_firmware_5.2.0_release_notes.pdf) · PDF, 4 KB

```
RN-GR350-520   |   Halden Positioning Systems
Page 1
GR-350 receiver firmware 5.2.0
Release notes RN-GR350-520, 8 December 2025. Replaces 5.1.3. For hardware revisions B, C and D.
New in this version
Area
Change
Tracking
Adds Galileo E6 and BeiDou B2b signals on multiband antennas.
Start-up
First RTK fixed after a cold start is about 20% faster.
Corrections (NTRIP)
The receiver now renews its login to the caster at a fixed interval while it is connected. This is for
networks that issue logins with an expiry time. It applies to all NTRIP profiles. There is no setting for it
on the display.
Corrections (radio)
Adds a 9600-baud option for 450 MHz base radios.
Modem
Band 66 preferred over band 4 where both are available.
Logging
Modem log keeps 14 days instead of 7.
Fixed
Ref.
Description
GR-2207
Position log could stop at 00:00 UTC if the USB drive was almost full.
GR-2231
HDOP shown as 0.0 on the display for a few seconds after start-up.
GR-2240
Receiver did not reconnect to NTRIP after a change of SIM until restarted twice.
Known issues
Ref.
Description
Workaround
GR-2262
Satellite page shows Galileo E6 as "unused" on A-20 antennas.
None needed. Display only.
GR-2268
Radio channel name is cut off after 12 characters.
Use short names.
GR-2271
Terrain compensation must be re-zeroed if hardware revision B units are
updated from 4.x.
Run Setup > Level after the update.
How the update is sent out
Over the air to receivers with automatic updates on, in two waves. Wave 1 starts on 15 December 2025. Wave 2 starts
on 2 February 2026. The wave for each receiver is in its configuration report, under Updates. The receiver installs the
update the next time it is switched on in coverage. To keep a receiver on its present version, set System > Updates >
Automatic to Off before its wave starts.
Going back to 5.1.3
A receiver on 5.2.0 cannot be taken back from the display or with the standard 5.1.3 file. Technical Support can issue
a signed downgrade package for one serial number. Request it on form TSR-G. The package installs from USB in
about 15 minutes. It clears the vehicle profile and the steering calibration, so export the profile first (Setup > Vehicle >
Export) and load it again afterwards. NTRIP and SIM settings are kept.
```

## Halden\_TSR-G\_rev7\_blank.docx

[Open the file](inputs/Halden_TSR-G_rev7_blank.docx) · Word document, 40 KB

**HALDEN POSITIONING SYSTEMS**

**Technical Support Request – Guidance and Positioning**

Form TSR-G, revision 7 (September 2025)

One form per serial number. Email the form and its attachments together to the support desk address on your support plan. Use this subject line: account number / serial number / severity / short description. A request that arrives complete goes to an engineer the same or next working day. A request with gaps goes back to the sender first.

##### 1. Account and contacts

| **Account holder**                        |     |
|-------------------------------------------|-----|
| **Halden account number**                 |     |
| **Support plan and end date**             |     |
| **Contact for this request (name, role)** |     |
| **Phone / email**                         |     |
| **Equipment user and location**           |     |
| **Ship-to address for parts or exchange** |     |

##### 2. Equipment

| **Product**                  |     | **Serial number**                        |     |
|------------------------------|-----|------------------------------------------|-----|
| **Hardware revision**        |     | **Firmware now installed**               |     |
| **Previous firmware**        |     | **Date firmware changed, and how**       |     |
| **Display model / firmware** |     | **Steering controller model / firmware** |     |
| **Antenna**                  |     | **Vehicle and implement**                |     |
| **Date installed**           |     | **Warranty end date**                    |     |

##### 3. Corrections

| **Network or base**                  |     | **Mount point / format**           |     |
|--------------------------------------|-----|------------------------------------|-----|
| **Connection (modem, radio, other)** |     | **Login name (no passwords)**      |     |
| **Max. correction age, RTK fixed**   |     | **Max. correction age, RTK float** |     |
| **SBAS fallback (on / off)**         |     | **SIM now fitted (ICCID)**         |     |

##### 4. Description of the problem

| **In one sentence**                                           |     |
|---------------------------------------------------------------|-----|
| **What happens, in order, including messages on the display** |     |
| **First seen (date)**                                         |     |
| **Last known good (date, firmware)**                          |     |
| **What changed in between**                                   |     |

##### 5. What the logs show

*Fill in from the position logs and Attachment B. Add a column for a second unit working nearby if you have one. A comparison unit saves days.*

|                                                                | **This unit** | **Comparison unit** |
|----------------------------------------------------------------|---------------|---------------------|
| **Serial number / firmware**                                   |               |                     |
| **Log period (local dates)**                                   |               |                     |
| **Hours in operation \***                                      |               |                     |
| **Losses of RTK fixed over 10 s: number, by cause group \*\*** |               |                     |
| **Time without RTK fixed, by cause group**                     |               |                     |
| **Time without RTK fixed, % of hours in operation**            |               |                     |
| **Longest single loss (mm:ss)**                                |               |                     |
| **Pattern in time, if any**                                    |               |                     |
| **Satellites, HDOP and correction age during the losses**      |               |                     |
| **Modem and network behavior during the losses**               |               |                     |

*\* From the first RTK fixed after key-on to the last record before key-off. Leave out breaks with the key off. A restart during a loss does not end the period. \*\* Cause groups are on the Attachment B page.*

##### 6. Troubleshooting already done

| **Date** | **What was done** | **Result** | **What it rules out** |
|----------|-------------------|------------|-----------------------|
|          |                   |            |                       |
|          |                   |            |                       |
|          |                   |            |                       |
|          |                   |            |                       |
|          |                   |            |                       |
|          |                   |            |                       |
|          |                   |            |                       |

##### 7. How to reproduce it

|     |
|-----|

##### 8. Severity and effect on the work

| **Level** | **Use when**                                                                                                                                           |
|-----------|--------------------------------------------------------------------------------------------------------------------------------------------------------|
| **S1**    | Unit steers unexpectedly or is unsafe, or the machine cannot be driven.                                                                                |
| **S2**    | Guidance is lost repeatedly, there is no workaround that holds the required accuracy, and field work that needs it is under way or due within 14 days. |
| **S3**    | Fault is intermittent and a workaround holds the required accuracy, or no field work is due within 14 days.                                            |
| **S4**    | Question or request for information.                                                                                                                   |

| **Severity requested**                       |     |
|----------------------------------------------|-----|
| **Effect on the work and dates that matter** |     |

##### 9. What you are asking Halden to do

*Number each item. Say what you need and by when.*

|     |
|-----|

##### 10. Remote session

| **Remote access to the display allowed (yes / no)** |     |
|-----------------------------------------------------|-----|
| **Days and times, and who to contact on site**      |     |

##### 11. Attachments

|       | **Item**                                                                     | **File name(s)** |
|-------|------------------------------------------------------------------------------|------------------|
| **A** | Configuration report, each unit (required)                                   |                  |
| **B** | Event list, .xlsx or .csv (required for any loss of position or corrections) |                  |
| **C** | Raw position log and modem log (required)                                    |                  |
| **D** | Operator notes, photos (optional)                                            |                  |

| **Submitted by** |     | **Date** |     |
|------------------|-----|----------|-----|

##### Attachment B – how to set out the event list

List every loss of RTK fixed longer than 10 seconds, in time order, one row each, for this unit and for the comparison unit. A loss starts at the first record where the GGA quality is not 4. It ends at the next record where the quality is 4 again. Do not list the first acquisition after key-on. If the unit was restarted during a loss, count it as one loss and say so in the notes.

| **Column**              | **Content**                                                                                            |
|-------------------------|--------------------------------------------------------------------------------------------------------|
| **Event**               | Running number, per unit                                                                               |
| **Unit**                | Serial number or machine name                                                                          |
| **Date**                | Local date                                                                                             |
| **Start UTC / End UTC** | hh:mm:ss, from the position log                                                                        |
| **Start local**         | hh:mm                                                                                                  |
| **Duration**            | mm:ss                                                                                                  |
| **Lowest quality**      | Lowest GGA quality reached (5 = RTK float, 1 = autonomous; 5 ranks above 1)                            |
| **Min. satellites**     | Lowest count during the loss                                                                           |
| **Max. HDOP**           | Highest value during the loss                                                                          |
| **Max. correction age** | Highest value reported during the loss, in seconds                                                     |
| **Modem log entry**     | Time and text of the modem log line that goes with the start of the loss, if there is one              |
| **Cause group**         | C = corrections stopped arriving; S = satellite view (shading, interference); P = power; U = not known |
| **Notes**               | Restarts, location, anything the operator saw                                                          |

## Kit\_schedule\_GL-2025-041.pdf

[Open the file](inputs/Kit_schedule_GL-2025-041.pdf) · PDF, 4 KB

```
GL-2025-041 Schedule A
Page 1
Arroyo Crest Produce Company
Grower Services, Riverside, California
Guidance equipment loan GL-2025-041: Schedule A, kit list and handover
Grower
Whitfield Family Farming, 41200 Warren Cutoff, San Jacinto, CA 92582
Signed for grower
Marisol Whitfield
Crop program
Fresh-market potatoes, spring and fall
Handover
18 March 2025, both kits installed and checked in the field the same day
Term
Three seasons, to 31 December 2027. Equipment remains the property of Arroyo Crest.
Kits
Item
Kit 1 (machine WDF T1)
Kit 2 (machine WDF T2)
Tractor
2016 Case IH Magnum 280
2014 New Holland T8.330
Implement
4-row bed lister, 12 ft
4-row bed shaper, 12 ft
Receiver
Halden GR-350, sn GR35-2503-01184
Halden GR-350, sn GR35-2503-01191
Display
Halden V10, sn V10-2502-00731
Halden V10, sn V10-2502-00738
Steering controller
Halden AS-2, sn AS2-2411-02290
Halden AS-2, sn AS2-2411-02294
Antenna
Halden A-30 multiband, roof center
Halden A-30 multiband, roof center
SIM fitted at handover
8901260407321184460
8901260407321184536
IVRN login
wdf-t1
wdf-t2
Firmware at handover
Receiver 5.1.0, display 3.8.2, controller 2.4.0
Receiver 5.1.0, display 3.8.2, controller 2.4.0
Corrections
Inland Valleys RTK Network (IVRN), mount point SJAC_RTCM32, over the receiver's internal LTE modem. Arroyo
Crest pays the subscription. There is one login for each receiver. A login works on one receiver at a time.
Support and warranty
Halden account
AC-20617, in the name of Arroyo Crest Produce Company
Support plan
Halden Priority, to 30 June 2026
Warranty
24 months parts and labor from installation, all items above, to 17 March 2027
Who contacts Halden
Arroyo Crest only, as account holder. The grower reports faults to Emeka Lewis, Precision Agriculture
Technician, (951) 555-0142, emeka.lewis@arroyocrestproduce.com
Exchange units ship to
Arroyo Crest Produce Company, Grower Services Shop, 2280 Palmyrita Yard Road, Riverside, CA
92507
For Arroyo Crest: Alice Mills, Grower Services Manager
For the grower: Marisol Whitfield, Owner
Signed 18 March 2025
Signed 18 March 2025
```

## Lawrence\_notes\_T1.txt

[Open the file](inputs/Lawrence_notes_T1.txt) · text, 2 KB

```
T1 GPS NOTES   Lawrence G.   (times are my watch, close enough)

Wed Nov 26 - last day I ran T1 in the fall. Steering good all day.
Wed Dec 17 - started T1 to move it to the barn. Screen said receiver
   updated to 5.2.0, hit OK. Didn't use the steering. T2 was already
   put away, not started again till January.

Mon Jan 12 - first day back out with T1, listing blk 5. Screen says
   CORRECTIONS LOST, about a minute and a half later it has gone from
   RTK to nothing. Steering kicks off with the first beep, RTK LOST -
   STEERING OFF. Comes back by itself after 5 or 6 min. Happened 5
   times or so, didn't write the times down.
   Took antenna cable off both ends, looked clean, no pinch, put it
   back tight. Did it again after that.
   Talked to Emeka, he said turn on logging both tractors. Done
   Mon night.

Tue Jan 13 - T1 listing blk 6. Andrea behind me on T2 shaping blk 5.
   8:05  dropped, 6 min. sat there
   9:10  dropped. Waited a minute or two then shut T1 all the way off
         and on again. Still took till about 9:15 to come back
   10:15 dropped
   11:20 dropped
   lunch 12:05 to 12:40, key off
   1:40  dropped
   2:45  dropped
   3:15  quick blink, under a minute, last pass along the eucalyptus.
         Both tractors have always done that there. Not the same thing
   Satellite bars were full on the big drops every time.
   Steered by hand on a couple of them, beds wandered 4 in or so. Had
   to relist 6 passes.
   Andrea had no drops on T2 all day.

Wed Jan 14 - Emeka said swap the SIM cards, so T1 has T2's card and
   T2 has T1's, did it before we started. T1 listing blk 7, T2 blk 6.
   7:15 and 7:20  blinks by the eucalyptus again, first two passes
   8:10  dropped
   9:15  dropped
   10:20 dropped
   11:30 dropped
   lunch 12 to 12:30
   1:30  dropped
   2:35  dropped
   So the card didn't change anything. Andrea had one blink by the
   trees around 3, nothing else.
   Left the cards swapped.
   Saved configs and logs to the USB about 4:30.

Marisol looked at the IVRN status page Tues and Wed, all green for
San Jacinto, no outages listed.
```

## T1\_T2\_config\_reports.txt

[Open the file](inputs/T1_T2_config_reports.txt) · text, 3 KB

```
================================================================
HALDEN GR-350 CONFIGURATION REPORT
================================================================
Created            2026-01-14 16:22 local (UTC-8)   from V10 display
Machine name       WDF T1

[Receiver]
Serial number      GR35-2503-01184
Hardware revision  C
Firmware           5.2.0
Firmware history   5.1.0  2025-03-18  factory
                   5.1.3  2025-08-06  automatic
                   5.2.0  2025-12-17  automatic
Options            RTK, GPS+GLO+GAL+BDS, steering output
Antenna            A-30 multiband   offset check OK
Antenna current    62 mA  OK
Supply voltage     13.8 V

[Updates]
Automatic          On
Update wave        1
Pending            none

[Corrections]
Source             NTRIP, internal modem
Caster             caster.ivrn:2101
Mount point        SJAC_RTCM32
Format             RTCM 3.2 MSM4
Login              wdf-t1
Password           ********
Send position      Yes, every 10 s
Max age RTK fixed  30 s
Max age RTK float  120 s
SBAS fallback      Off

[Modem]
SIM ICCID          8901260407321184536
APN                halden.iot
Network            LTE, home, bands 4 12 66
Signal             good

[Position output]
To AS-2            10 Hz
Log                GGA 5 s, ZDA 300 s, UTC, USB
Datum              NAD83(2011)

[Display]
Model              V10   sn V10-2502-00731
Firmware           3.8.2
Steer only with    RTK fixed
Warning texts      CORRECTIONS LOST / RTK LOST - STEERING OFF

[Steering]
Controller         AS-2  sn AS2-2411-02290   firmware 2.4.0
Vehicle profile    Magnum 280
Wheelbase          120.5 in
Antenna height     126.0 in
Aggressiveness     105%
Implement          Bed lister 4-row
Swath              144.0 in

================================================================
HALDEN GR-350 CONFIGURATION REPORT
================================================================
Created            2026-01-14 16:35 local (UTC-8)   from V10 display
Machine name       WDF T2

[Receiver]
Serial number      GR35-2503-01191
Hardware revision  C
Firmware           5.1.3
Firmware history   5.1.0  2025-03-18  factory
                   5.1.3  2025-08-06  automatic
Options            RTK, GPS+GLO+GAL+BDS, steering output
Antenna            A-30 multiband   offset check OK
Antenna current    60 mA  OK
Supply voltage     13.6 V

[Updates]
Automatic          On
Update wave        2
Pending            5.2.0, from 2026-02-02

[Corrections]
Source             NTRIP, internal modem
Caster             caster.ivrn:2101
Mount point        SJAC_RTCM32
Format             RTCM 3.2 MSM4
Login              wdf-t2
Password           ********
Send position      Yes, every 10 s
Max age RTK fixed  30 s
Max age RTK float  120 s
SBAS fallback      Off

[Modem]
SIM ICCID          8901260407321184460
APN                halden.iot
Network            LTE, home, bands 4 12 66
Signal             good

[Position output]
To AS-2            10 Hz
Log                GGA 5 s, ZDA 300 s, UTC, USB
Datum              NAD83(2011)

[Display]
Model              V10   sn V10-2502-00738
Firmware           3.8.2
Steer only with    RTK fixed
Warning texts      CORRECTIONS LOST / RTK LOST - STEERING OFF

[Steering]
Controller         AS-2  sn AS2-2411-02294   firmware 2.4.0
Vehicle profile    T8.330
Wheelbase          135.4 in
Antenna height     129.5 in
Aggressiveness     100%
Implement          Bed shaper 4-row
Swath              144.0 in
```

## T1\_modem\_log\_0113-0114.log

[Open the file](inputs/T1_modem_log_0113-0114.log) · log, 56 KB

```
# Halden GR-350 modem log  sn=GR35-2503-01184  machine=WDF T1  time=UTC
2026-01-13T15:02:10Z  BOOT  GR-350 sn=GR35-2503-01184 fw=5.2.0 reset=power-on
2026-01-13T15:02:16Z  SIM   ready iccid=8901260407321184460
2026-01-13T15:02:28Z  LTE   registered home band=12 rsrp=-89dBm
2026-01-13T15:02:30Z  PDP   context 1 active apn=halden.iot ip=10.56.170.233
2026-01-13T15:02:32Z  NTRIP connect caster.ivrn:2101 mount=SJAC_RTCM32 user=wdf-t1
2026-01-13T15:02:32Z  TCP   open ok 75 ms
2026-01-13T15:02:33Z  NTRIP < 200 OK
2026-01-13T15:02:34Z  NTRIP stream open, RTCM 3.2 MSM4 1074 1084 1094 1124 1005 sta=0417
2026-01-13T15:03:40Z  STAT  LTE reg=home rsrp=-89dBm rsrq=-12dB sinr=16dB
2026-01-13T15:05:40Z  STAT  LTE reg=home rsrp=-91dBm rsrq=-10dB sinr=14dB
2026-01-13T15:07:40Z  STAT  LTE reg=home rsrp=-97dBm rsrq=-9dB sinr=13dB
2026-01-13T15:09:40Z  STAT  LTE reg=home rsrp=-86dBm rsrq=-11dB sinr=17dB
2026-01-13T15:11:40Z  STAT  LTE reg=home rsrp=-92dBm rsrq=-10dB sinr=11dB
2026-01-13T15:13:40Z  STAT  LTE reg=home rsrp=-92dBm rsrq=-12dB sinr=9dB
2026-01-13T15:15:40Z  STAT  LTE reg=home rsrp=-97dBm rsrq=-8dB sinr=12dB
2026-01-13T15:17:40Z  STAT  LTE reg=home rsrp=-94dBm rsrq=-9dB sinr=14dB
2026-01-13T15:19:40Z  STAT  LTE reg=home rsrp=-96dBm rsrq=-12dB sinr=11dB
2026-01-13T15:21:40Z  STAT  LTE reg=home rsrp=-87dBm rsrq=-12dB sinr=15dB
2026-01-13T15:23:40Z  STAT  LTE reg=home rsrp=-87dBm rsrq=-11dB sinr=9dB
2026-01-13T15:25:40Z  STAT  LTE reg=home rsrp=-87dBm rsrq=-10dB sinr=9dB
2026-01-13T15:27:40Z  STAT  LTE reg=home rsrp=-92dBm rsrq=-9dB sinr=14dB
2026-01-13T15:29:40Z  STAT  LTE reg=home rsrp=-86dBm rsrq=-11dB sinr=16dB
2026-01-13T15:31:40Z  STAT  LTE reg=home rsrp=-95dBm rsrq=-11dB sinr=17dB
2026-01-13T15:33:40Z  STAT  LTE reg=home rsrp=-97dBm rsrq=-12dB sinr=14dB
2026-01-13T15:35:40Z  STAT  LTE reg=home rsrp=-95dBm rsrq=-12dB sinr=17dB
2026-01-13T15:37:40Z  STAT  LTE reg=home rsrp=-94dBm rsrq=-10dB sinr=15dB
2026-01-13T15:39:40Z  STAT  LTE reg=home rsrp=-86dBm rsrq=-9dB sinr=15dB
2026-01-13T15:41:40Z  STAT  LTE reg=home rsrp=-93dBm rsrq=-10dB sinr=15dB
2026-01-13T15:43:40Z  STAT  LTE reg=home rsrp=-89dBm rsrq=-10dB sinr=16dB
2026-01-13T15:45:40Z  STAT  LTE reg=home rsrp=-96dBm rsrq=-9dB sinr=10dB
2026-01-13T15:47:40Z  STAT  LTE reg=home rsrp=-96dBm rsrq=-8dB sinr=8dB
2026-01-13T15:49:40Z  STAT  LTE reg=home rsrp=-86dBm rsrq=-9dB sinr=17dB
2026-01-13T15:51:40Z  STAT  LTE reg=home rsrp=-92dBm rsrq=-12dB sinr=8dB
2026-01-13T15:53:40Z  STAT  LTE reg=home rsrp=-92dBm rsrq=-8dB sinr=12dB
2026-01-13T15:55:40Z  STAT  LTE reg=home rsrp=-87dBm rsrq=-10dB sinr=11dB
2026-01-13T15:57:40Z  STAT  LTE reg=home rsrp=-94dBm rsrq=-9dB sinr=9dB
2026-01-13T15:59:40Z  STAT  LTE reg=home rsrp=-97dBm rsrq=-10dB sinr=11dB
2026-01-13T16:01:40Z  STAT  LTE reg=home rsrp=-89dBm rsrq=-10dB sinr=10dB
2026-01-13T16:02:34Z  NTRIP login renewal start
2026-01-13T16:02:34Z  NTRIP connect caster.ivrn:2101 mount=SJAC_RTCM32 user=wdf-t1
2026-01-13T16:02:34Z  TCP   open ok 70 ms
2026-01-13T16:02:35Z  NTRIP < 401 Unauthorized "user wdf-t1 already connected"
2026-01-13T16:02:35Z  NTRIP session not open, retry 1 in 60 s
2026-01-13T16:03:35Z  NTRIP connect caster.ivrn:2101 mount=SJAC_RTCM32 user=wdf-t1
2026-01-13T16:03:35Z  TCP   open ok 153 ms
2026-01-13T16:03:36Z  NTRIP < 401 Unauthorized "user wdf-t1 already connected"
2026-01-13T16:03:36Z  NTRIP session not open, retry 2 in 60 s
2026-01-13T16:03:40Z  STAT  LTE reg=home rsrp=-96dBm rsrq=-12dB sinr=11dB
2026-01-13T16:04:36Z  NTRIP connect caster.ivrn:2101 mount=SJAC_RTCM32 user=wdf-t1
2026-01-13T16:04:36Z  TCP   open ok 129 ms
2026-01-13T16:04:37Z  NTRIP < 401 Unauthorized "user wdf-t1 already connected"
2026-01-13T16:04:37Z  NTRIP session not open, retry 3 in 60 s
2026-01-13T16:05:37Z  NTRIP connect caster.ivrn:2101 mount=SJAC_RTCM32 user=wdf-t1
2026-01-13T16:05:37Z  TCP   open ok 70 ms
2026-01-13T16:05:38Z  NTRIP < 401 Unauthorized "user wdf-t1 already connected"
2026-01-13T16:05:38Z  NTRIP session not open, retry 4 in 60 s
2026-01-13T16:05:40Z  STAT  LTE reg=home rsrp=-87dBm rsrq=-9dB sinr=14dB
2026-01-13T16:06:38Z  NTRIP connect caster.ivrn:2101 mount=SJAC_RTCM32 user=wdf-t1
2026-01-13T16:06:38Z  TCP   open ok 168 ms
2026-01-13T16:06:39Z  NTRIP < 401 Unauthorized "user wdf-t1 already connected"
2026-01-13T16:06:39Z  NTRIP session not open, retry 5 in 60 s
2026-01-13T16:07:39Z  NTRIP connect caster.ivrn:2101 mount=SJAC_RTCM32 user=wdf-t1
2026-01-13T16:07:39Z  TCP   open ok 119 ms
2026-01-13T16:07:40Z  NTRIP < 401 Unauthorized "user wdf-t1 already connected"
2026-01-13T16:07:40Z  NTRIP session not open, retry 6 in 60 s
2026-01-13T16:07:40Z  STAT  LTE reg=home rsrp=-96dBm rsrq=-12dB sinr=12dB
2026-01-13T16:08:40Z  NTRIP connect caster.ivrn:2101 mount=SJAC_RTCM32 user=wdf-t1
2026-01-13T16:08:40Z  TCP   open ok 80 ms
2026-01-13T16:08:41Z  NTRIP < 200 OK
2026-01-13T16:08:42Z  NTRIP stream open, RTCM 3.2 MSM4 1074 1084 1094 1124 1005 sta=0417
2026-01-13T16:09:40Z  STAT  LTE reg=home rsrp=-95dBm rsrq=-12dB sinr=9dB
2026-01-13T16:11:40Z  STAT  LTE reg=home rsrp=-86dBm rsrq=-12dB sinr=13dB
2026-01-13T16:13:40Z  STAT  LTE reg=home rsrp=-91dBm rsrq=-10dB sinr=11dB
2026-01-13T16:15:40Z  STAT  LTE reg=home rsrp=-88dBm rsrq=-11dB sinr=14dB
2026-01-13T16:17:40Z  STAT  LTE reg=home rsrp=-95dBm rsrq=-10dB sinr=17dB
2026-01-13T16:19:40Z  STAT  LTE reg=home rsrp=-97dBm rsrq=-12dB sinr=10dB
2026-01-13T16:21:40Z  STAT  LTE reg=home rsrp=-87dBm rsrq=-10dB sinr=15dB
2026-01-13T16:23:40Z  STAT  LTE reg=home rsrp=-88dBm rsrq=-12dB sinr=8dB
2026-01-13T16:25:40Z  STAT  LTE reg=home rsrp=-86dBm rsrq=-10dB sinr=14dB
2026-01-13T16:27:40Z  STAT  LTE reg=home rsrp=-97dBm rsrq=-10dB sinr=16dB
2026-01-13T16:29:40Z  STAT  LTE reg=home rsrp=-92dBm rsrq=-9dB sinr=17dB
2026-01-13T16:31:40Z  STAT  LTE reg=home rsrp=-90dBm rsrq=-11dB sinr=17dB
2026-01-13T16:33:40Z  STAT  LTE reg=home rsrp=-85dBm rsrq=-11dB sinr=13dB
2026-01-13T16:35:40Z  STAT  LTE reg=home rsrp=-97dBm rsrq=-12dB sinr=17dB
2026-01-13T16:37:40Z  STAT  LTE reg=home rsrp=-92dBm rsrq=-11dB sinr=17dB
2026-01-13T16:39:40Z  STAT  LTE reg=home rsrp=-92dBm rsrq=-12dB sinr=8dB
2026-01-13T16:41:40Z  STAT  LTE reg=home rsrp=-85dBm rsrq=-8dB sinr=8dB
2026-01-13T16:43:40Z  STAT  LTE reg=home rsrp=-93dBm rsrq=-12dB sinr=8dB
2026-01-13T16:45:40Z  STAT  LTE reg=home rsrp=-93dBm rsrq=-9dB sinr=11dB
2026-01-13T16:47:40Z  STAT  LTE reg=home rsrp=-96dBm rsrq=-10dB sinr=16dB
2026-01-13T16:49:40Z  STAT  LTE reg=home rsrp=-90dBm rsrq=-12dB sinr=9dB
2026-01-13T16:51:40Z  STAT  LTE reg=home rsrp=-93dBm rsrq=-12dB sinr=12dB
2026-01-13T16:53:40Z  STAT  LTE reg=home rsrp=-94dBm rsrq=-9dB sinr=15dB
2026-01-13T16:55:40Z  STAT  LTE reg=home rsrp=-96dBm rsrq=-10dB sinr=15dB
2026-01-13T16:57:40Z  STAT  LTE reg=home rsrp=-92dBm rsrq=-11dB sinr=10dB
2026-01-13T16:59:40Z  STAT  LTE reg=home rsrp=-90dBm rsrq=-11dB sinr=14dB
2026-01-13T17:01:40Z  STAT  LTE reg=home rsrp=-97dBm rsrq=-8dB sinr=10dB
2026-01-13T17:03:40Z  STAT  LTE reg=home rsrp=-94dBm rsrq=-9dB sinr=15dB
2026-01-13T17:05:40Z  STAT  LTE reg=home rsrp=-85dBm rsrq=-8dB sinr=9dB
2026-01-13T17:07:40Z  STAT  LTE reg=home rsrp=-97dBm rsrq=-11dB sinr=16dB
2026-01-13T17:08:42Z  NTRIP login renewal start
2026-01-13T17:08:42Z  NTRIP connect caster.ivrn:2101 mount=SJAC_RTCM32 user=wdf-t1
2026-01-13T17:08:42Z  TCP   open ok 110 ms
2026-01-13T17:08:43Z  NTRIP < 401 Unauthorized "user wdf-t1 already connected"
2026-01-13T17:08:43Z  NTRIP session not open, retry 1 in 60 s
2026-01-13T17:09:40Z  STAT  LTE reg=home rsrp=-85dBm rsrq=-11dB sinr=10dB
2026-01-13T17:09:43Z  NTRIP connect caster.ivrn:2101 mount=SJAC_RTCM32 user=wdf-t1
2026-01-13T17:09:43Z  TCP   open ok 119 ms
2026-01-13T17:09:44Z  NTRIP < 401 Unauthorized "user wdf-t1 already connected"
2026-01-13T17:09:44Z  NTRIP session not open, retry 2 in 60 s
2026-01-13T17:10:40Z  PWR   supply lost
2026-01-13T17:11:15Z  BOOT  GR-350 sn=GR35-2503-01184 fw=5.2.0 reset=power-on
2026-01-13T17:11:21Z  SIM   ready iccid=8901260407321184460
2026-01-13T17:11:32Z  LTE   registered home band=66 rsrp=-94dBm
2026-01-13T17:11:34Z  PDP   context 1 active apn=halden.iot ip=10.65.66.4
2026-01-13T17:11:36Z  NTRIP connect caster.ivrn:2101 mount=SJAC_RTCM32 user=wdf-t1
2026-01-13T17:11:36Z  TCP   open ok 112 ms
2026-01-13T17:11:37Z  NTRIP < 401 Unauthorized "user wdf-t1 already connected"
2026-01-13T17:11:37Z  NTRIP session not open, retry 1 in 60 s
2026-01-13T17:12:37Z  NTRIP connect caster.ivrn:2101 mount=SJAC_RTCM32 user=wdf-t1
2026-01-13T17:12:37Z  TCP   open ok 123 ms
2026-01-13T17:12:38Z  NTRIP < 401 Unauthorized "user wdf-t1 already connected"
2026-01-13T17:12:38Z  NTRIP session not open, retry 2 in 60 s
2026-01-13T17:12:45Z  STAT  LTE reg=home rsrp=-87dBm rsrq=-8dB sinr=11dB
2026-01-13T17:13:38Z  NTRIP connect caster.ivrn:2101 mount=SJAC_RTCM32 user=wdf-t1
2026-01-13T17:13:38Z  TCP   open ok 185 ms
2026-01-13T17:13:39Z  NTRIP < 200 OK
2026-01-13T17:13:40Z  NTRIP stream open, RTCM 3.2 MSM4 1074 1084 1094 1124 1005 sta=0417
2026-01-13T17:14:45Z  STAT  LTE reg=home rsrp=-96dBm rsrq=-9dB sinr=13dB
2026-01-13T17:16:45Z  STAT  LTE reg=home rsrp=-97dBm rsrq=-12dB sinr=8dB
2026-01-13T17:18:45Z  STAT  LTE reg=home rsrp=-91dBm rsrq=-12dB sinr=8dB
2026-01-13T17:20:45Z  STAT  LTE reg=home rsrp=-89dBm rsrq=-9dB sinr=11dB
2026-01-13T17:22:45Z  STAT  LTE reg=home rsrp=-95dBm rsrq=-9dB sinr=10dB
2026-01-13T17:24:45Z  STAT  LTE reg=home rsrp=-97dBm rsrq=-10dB sinr=8dB
2026-01-13T17:26:45Z  STAT  LTE reg=home rsrp=-89dBm rsrq=-11dB sinr=14dB
2026-01-13T17:28:45Z  STAT  LTE reg=home rsrp=-95dBm rsrq=-11dB sinr=12dB
2026-01-13T17:30:45Z  STAT  LTE reg=home rsrp=-97dBm rsrq=-9dB sinr=14dB
2026-01-13T17:32:45Z  STAT  LTE reg=home rsrp=-89dBm rsrq=-8dB sinr=13dB
2026-01-13T17:34:45Z  STAT  LTE reg=home rsrp=-94dBm rsrq=-11dB sinr=16dB
2026-01-13T17:36:45Z  STAT  LTE reg=home rsrp=-87dBm rsrq=-8dB sinr=17dB
2026-01-13T17:38:45Z  STAT  LTE reg=home rsrp=-91dBm rsrq=-8dB sinr=8dB
2026-01-13T17:40:45Z  STAT  LTE reg=home rsrp=-88dBm rsrq=-11dB sinr=13dB
2026-01-13T17:42:45Z  STAT  LTE reg=home rsrp=-88dBm rsrq=-9dB sinr=17dB
2026-01-13T17:44:45Z  STAT  LTE reg=home rsrp=-85dBm rsrq=-11dB sinr=9dB
2026-01-13T17:46:45Z  STAT  LTE reg=home rsrp=-88dBm rsrq=-11dB sinr=12dB
2026-01-13T17:48:45Z  STAT  LTE reg=home rsrp=-89dBm rsrq=-8dB sinr=8dB
2026-01-13T17:50:45Z  STAT  LTE reg=home rsrp=-91dBm rsrq=-9dB sinr=8dB
2026-01-13T17:52:45Z  STAT  LTE reg=home rsrp=-97dBm rsrq=-11dB sinr=8dB
2026-01-13T17:54:45Z  STAT  LTE reg=home rsrp=-87dBm rsrq=-9dB sinr=8dB
2026-01-13T17:56:45Z  STAT  LTE reg=home rsrp=-87dBm rsrq=-8dB sinr=12dB
2026-01-13T17:58:45Z  STAT  LTE reg=home rsrp=-91dBm rsrq=-10dB sinr=17dB
2026-01-13T18:00:45Z  STAT  LTE reg=home rsrp=-92dBm rsrq=-12dB sinr=13dB
2026-01-13T18:02:45Z  STAT  LTE reg=home rsrp=-96dBm rsrq=-10dB sinr=11dB
2026-01-13T18:04:45Z  STAT  LTE reg=home rsrp=-95dBm rsrq=-8dB sinr=9dB
2026-01-13T18:06:45Z  STAT  LTE reg=home rsrp=-92dBm rsrq=-10dB sinr=17dB
2026-01-13T18:08:45Z  STAT  LTE reg=home rsrp=-95dBm rsrq=-11dB sinr=10dB
2026-01-13T18:10:45Z  STAT  LTE reg=home rsrp=-89dBm rsrq=-12dB sinr=17dB
2026-01-13T18:12:45Z  STAT  LTE reg=home rsrp=-95dBm rsrq=-11dB sinr=17dB
2026-01-13T18:13:40Z  NTRIP login renewal start
2026-01-13T18:13:40Z  NTRIP connect caster.ivrn:2101 mount=SJAC_RTCM32 user=wdf-t1
2026-01-13T18:13:40Z  TCP   open ok 130 ms
2026-01-13T18:13:41Z  NTRIP < 401 Unauthorized "user wdf-t1 already connected"
2026-01-13T18:13:41Z  NTRIP session not open, retry 1 in 60 s
2026-01-13T18:14:41Z  NTRIP connect caster.ivrn:2101 mount=SJAC_RTCM32 user=wdf-t1
2026-01-13T18:14:41Z  TCP   open ok 133 ms
2026-01-13T18:14:42Z  NTRIP < 401 Unauthorized "user wdf-t1 already connected"
2026-01-13T18:14:42Z  NTRIP session not open, retry 2 in 60 s
2026-01-13T18:14:45Z  STAT  LTE reg=home rsrp=-89dBm rsrq=-8dB sinr=13dB

… (the rest is in the original file)
```

## T1\_position\_log\_0113-0114.nmea.txt

[Open the file](inputs/T1_position_log_0113-0114.nmea.txt) · text, 947 KB

```
# Halden GR-350 position log  export V10 display
# machine=WDF T1  sn=GR35-2503-01184  fw=5.2.0  interval=5s  sentences=GGA,ZDA  time=UTC
# --- file 1 of 2  2026-01-13 ---
$GNZDA,150235.00,13,01,2026,00,00*7D
$GNGGA,150235.00,3348.9831282,N,11701.1222490,W,1,21,0.7,455.057,M,-32.4,M,,*45
$GNGGA,150240.00,3348.9839655,N,11701.1210763,W,5,21,0.8,453.999,M,-32.4,M,2.0,0417*67
$GNGGA,150245.00,3348.9838984,N,11701.1210558,W,5,22,0.7,453.294,M,-32.4,M,2.0,0417*60
$GNGGA,150250.00,3348.9839896,N,11701.1210389,W,5,22,0.6,453.929,M,-32.4,M,2.0,0417*61
$GNGGA,150255.00,3348.9839465,N,11701.1212515,W,5,21,0.6,454.285,M,-32.4,M,2.0,0417*6C
$GNGGA,150300.00,3348.9838862,N,11701.1212656,W,5,21,0.8,453.785,M,-32.4,M,2.0,0417*6F
$GNGGA,150305.00,3348.9838440,N,11701.1211816,W,5,22,0.6,454.264,M,-32.4,M,1.0,0417*6C
$GNGGA,150310.00,3348.9840016,N,11701.1212019,W,5,22,0.6,453.642,M,-32.4,M,1.0,0417*63
$GNGGA,150315.00,3348.9841835,N,11701.1213216,W,5,22,0.7,454.610,M,-32.4,M,1.0,0417*63
$GNGGA,150320.00,3348.9841952,N,11701.1213076,W,5,22,0.6,453.691,M,-32.4,M,1.0,0417*6E
$GNGGA,150325.00,3348.9840134,N,11701.1210597,W,5,22,0.5,454.350,M,-32.4,M,1.0,0417*67
$GNGGA,150330.00,3348.9839105,N,11701.1214064,W,5,22,0.6,453.548,M,-32.4,M,3.0,0417*6B
$GNGGA,150335.00,3348.9839926,N,11701.1211753,W,4,22,0.6,454.112,M,-32.4,M,1.0,0417*6E
$GNGGA,150340.00,3348.9839998,N,11701.1211731,W,4,22,0.7,454.087,M,-32.4,M,1.0,0417*61
$GNGGA,150345.00,3348.9840011,N,11701.1211731,W,4,22,0.7,454.099,M,-32.4,M,3.0,0417*6F
$GNGGA,150350.00,3348.9839975,N,11701.1211761,W,4,22,0.8,454.118,M,-32.4,M,1.0,0417*6E
$GNGGA,150355.00,3348.9839978,N,11701.1211801,W,4,22,0.6,454.107,M,-32.4,M,3.0,0417*6D
$GNGGA,150400.00,3348.9839944,N,11701.1211681,W,4,22,0.5,454.124,M,-32.4,M,1.0,0417*63
$GNGGA,150405.00,3348.9840031,N,11701.1211626,W,4,22,0.6,454.116,M,-32.4,M,1.0,0417*6C
$GNGGA,150410.00,3348.9840001,N,11701.1211684,W,4,22,0.6,454.105,M,-32.4,M,1.0,0417*61
$GNGGA,150415.00,3348.9839973,N,11701.1211730,W,4,22,0.5,454.107,M,-32.4,M,1.0,0417*69
$GNGGA,150420.00,3348.9839999,N,11701.1211757,W,4,22,0.6,454.110,M,-32.4,M,2.0,0417*6C
$GNGGA,150425.00,3348.9839945,N,11701.1211748,W,4,22,0.7,454.095,M,-32.4,M,2.0,0417*6B
$GNGGA,150430.00,3348.9840007,N,11701.1211714,W,4,22,0.5,454.105,M,-32.4,M,2.0,0417*6D
$GNGGA,150435.00,3348.9840042,N,11701.1211799,W,4,22,0.6,454.109,M,-32.4,M,2.0,0417*63
$GNGGA,150440.00,3348.9840049,N,11701.1211806,W,4,23,0.6,454.124,M,-32.4,M,1.0,0417*6E
$GNGGA,150445.00,3348.9839954,N,11701.1211761,W,4,23,0.6,454.086,M,-32.4,M,2.0,0417*64
$GNGGA,150450.00,3348.9840049,N,11701.1211671,W,4,24,0.6,454.104,M,-32.4,M,1.0,0417*64
$GNGGA,150455.00,3348.9839966,N,11701.1211773,W,4,24,0.6,454.110,M,-32.4,M,1.0,0417*6D
$GNGGA,150500.00,3348.9840046,N,11701.1211774,W,4,24,0.5,454.108,M,-32.4,M,2.0,0417*67
$GNGGA,150505.00,3348.9840013,N,11701.1211766,W,4,25,0.7,454.106,M,-32.4,M,1.0,0417*6F
$GNGGA,150510.00,3348.9840008,N,11701.1211641,W,4,24,0.8,454.100,M,-32.4,M,1.0,0417*6D
$GNGGA,150515.00,3348.9839991,N,11701.1211683,W,4,24,0.7,454.114,M,-32.4,M,1.0,0417*6B
$GNGGA,150520.00,3348.9840006,N,11701.1211818,W,4,24,0.7,454.095,M,-32.4,M,3.0,0417*62
$GNGGA,150525.00,3348.9840030,N,11701.1211715,W,4,24,0.6,454.113,M,-32.4,M,2.0,0417*6F
$GNGGA,150530.00,3348.9839963,N,11701.1211738,W,4,24,0.8,454.125,M,-32.4,M,2.0,0417*6E
$GNGGA,150535.00,3348.9839974,N,11701.1211732,W,4,24,0.6,454.106,M,-32.4,M,2.0,0417*68
$GNGGA,150540.00,3348.9840057,N,11701.1211677,W,4,25,0.7,454.129,M,-32.4,M,1.0,0417*62
$GNGGA,150545.00,3348.9840041,N,11701.1211815,W,4,25,0.8,454.094,M,-32.4,M,1.0,0417*62
$GNGGA,150550.00,3348.9839968,N,11701.1211727,W,4,25,0.6,454.128,M,-32.4,M,2.0,0417*6F
$GNGGA,150555.00,3348.9839973,N,11701.1211799,W,4,25,0.6,454.103,M,-32.4,M,1.0,0417*6F
$GNGGA,150600.00,3348.9839964,N,11701.1211776,W,4,25,0.6,454.113,M,-32.4,M,1.0,0417*6A
$GNGGA,150605.00,3348.9839989,N,11701.1211669,W,4,25,0.5,454.126,M,-32.4,M,1.0,0417*66
$GNGGA,150610.00,3348.9839938,N,11701.1211679,W,4,25,0.7,454.133,M,-32.4,M,1.0,0417*6F
$GNGGA,150615.00,3348.9839975,N,11701.1211750,W,4,24,0.8,454.102,M,-32.4,M,1.0,0417*65
$GNGGA,150620.00,3348.9839905,N,11701.1211819,W,4,24,0.6,454.123,M,-32.4,M,1.0,0417*6B
$GNGGA,150625.00,3348.9840005,N,11701.1211780,W,4,24,0.8,454.117,M,-32.4,M,1.0,0417*6F
$GNGGA,150630.00,3348.9839953,N,11701.1211716,W,4,24,0.7,454.131,M,-32.4,M,2.0,0417*68
$GNGGA,150635.00,3348.9906250,N,11701.1211727,W,4,24,0.7,454.137,M,-32.4,M,1.0,0417*6F
$GNGGA,150640.00,3348.9972494,N,11701.1211801,W,4,25,0.7,454.158,M,-32.4,M,3.0,0417*61
$GNGGA,150645.00,3349.0038779,N,11701.1211731,W,4,25,0.7,454.188,M,-32.4,M,1.0,0417*68
$GNGGA,150650.00,3349.0105058,N,11701.1211728,W,4,25,0.7,454.220,M,-32.4,M,1.0,0417*6E
$GNGGA,150655.00,3349.0171325,N,11701.1211867,W,4,25,0.6,454.229,M,-32.4,M,2.0,0417*6E
$GNGGA,150700.00,3349.0237632,N,11701.1211680,W,4,25,0.6,454.245,M,-32.4,M,1.0,0417*63
$GNGGA,150705.00,3349.0303881,N,11701.1211769,W,4,25,0.7,454.247,M,-32.4,M,1.0,0417*63
$GNGGA,150710.00,3349.0370120,N,11701.1211654,W,4,25,0.5,454.273,M,-32.4,M,1.0,0417*6B
$GNGGA,150715.00,3349.0436327,N,11701.1211679,W,4,25,0.8,454.301,M,-32.4,M,1.0,0417*68
$GNGGA,150720.00,3349.0502619,N,11701.1211838,W,4,25,0.5,454.335,M,-32.4,M,1.0,0417*61
$GNGGA,150725.00,3349.0568861,N,11701.1211706,W,4,25,0.6,454.351,M,-32.4,M,2.0,0417*69
$GNGGA,150730.00,3349.0635059,N,11701.1211773,W,4,25,0.6,454.352,M,-32.4,M,2.0,0417*64
$GNZDA,150735.00,13,01,2026,00,00*78
$GNGGA,150735.00,3349.0701394,N,11701.1211801,W,4,25,0.7,454.374,M,-32.4,M,1.0,0417*69
$GNGGA,150740.00,3349.0767590,N,11701.1211656,W,4,24,0.7,454.416,M,-32.4,M,1.0,0417*67
$GNGGA,150745.00,3349.0833949,N,11701.1211762,W,4,25,0.8,454.435,M,-32.4,M,2.0,0417*6E
$GNGGA,150750.00,3349.0900243,N,11701.1211762,W,4,25,0.6,454.440,M,-32.4,M,1.0,0417*65
$GNGGA,150755.00,3349.0966437,N,11701.1211735,W,4,25,0.5,454.494,M,-32.4,M,1.0,0417*6D
$GNGGA,150800.00,3349.1032691,N,11701.1211626,W,4,25,0.8,454.528,M,-32.4,M,1.0,0417*6D
$GNGGA,150805.00,3349.1099023,N,11701.1211722,W,4,25,0.6,454.523,M,-32.4,M,1.0,0417*66
$GNGGA,150810.00,3349.1165252,N,11701.1211670,W,4,25,0.6,454.562,M,-32.4,M,1.0,0417*67
$GNGGA,150815.00,3349.1231545,N,11701.1211638,W,4,24,0.6,454.577,M,-32.4,M,1.0,0417*68
$GNGGA,150820.00,3349.1297722,N,11701.1211701,W,4,24,0.8,454.617,M,-32.4,M,1.0,0417*61
$GNGGA,150825.00,3349.1364039,N,11701.1211717,W,4,24,0.7,454.631,M,-32.4,M,3.0,0417*6A
$GNGGA,150830.00,3349.1430229,N,11701.1211645,W,4,24,0.6,454.638,M,-32.4,M,2.0,0417*64
$GNGGA,150835.00,3349.1496551,N,11701.1211721,W,4,25,0.8,454.668,M,-32.4,M,1.0,0417*6F
$GNGGA,150840.00,3349.1562766,N,11701.1211802,W,4,25,0.7,454.683,M,-32.4,M,2.0,0417*66
$GNGGA,150845.00,3349.1629130,N,11701.1211785,W,4,25,0.7,454.690,M,-32.4,M,2.0,0417*68
$GNGGA,150850.00,3349.1695354,N,11701.1211654,W,4,25,0.6,454.736,M,-32.4,M,3.0,0417*6B
$GNGGA,150855.00,3349.1761569,N,11701.1211638,W,4,25,0.7,454.759,M,-32.4,M,2.0,0417*6F
$GNGGA,150900.00,3349.1827913,N,11701.1211716,W,4,25,0.7,454.775,M,-32.4,M,3.0,0417*60
$GNGGA,150905.00,3349.1894173,N,11701.1211773,W,4,25,0.6,454.804,M,-32.4,M,1.0,0417*6A
$GNGGA,150910.00,3349.1960456,N,11701.1211703,W,4,25,0.7,454.807,M,-32.4,M,1.0,0417*63
$GNGGA,150915.00,3349.2013826,N,11701.1210126,W,4,25,0.5,454.830,M,-32.4,M,1.0,0417*65
$GNGGA,150920.00,3349.2039022,N,11701.1205549,W,4,25,0.6,454.830,M,-32.4,M,2.0,0417*6E
$GNGGA,150925.00,3349.2051798,N,11701.1200984,W,4,25,0.6,454.841,M,-32.4,M,1.0,0417*6E
$GNGGA,150930.00,3349.2047482,N,11701.1196491,W,4,25,0.7,454.854,M,-32.4,M,2.0,0417*66
$GNGGA,150935.00,3349.2027683,N,11701.1191966,W,4,25,0.7,454.819,M,-32.4,M,1.0,0417*6E
$GNGGA,150940.00,3349.1993873,N,11701.1187968,W,4,25,0.7,454.817,M,-32.4,M,1.0,0417*6F
$GNGGA,150945.00,3349.1927590,N,11701.1188042,W,4,25,0.7,454.804,M,-32.4,M,3.0,0417*6B
$GNGGA,150950.00,3349.1861337,N,11701.1188019,W,4,25,0.7,454.754,M,-32.4,M,1.0,0417*61
$GNGGA,150955.00,3349.1795143,N,11701.1188051,W,4,25,0.7,454.759,M,-32.4,M,1.0,0417*60
$GNGGA,151000.00,3349.1728899,N,11701.1187962,W,4,24,0.6,454.714,M,-32.4,M,2.0,0417*6C
$GNGGA,151005.00,3349.1662514,N,11701.1187958,W,4,24,0.6,454.721,M,-32.4,M,2.0,0417*61
$GNGGA,151010.00,3349.1596376,N,11701.1187940,W,4,24,0.6,454.707,M,-32.4,M,1.0,0417*61
$GNGGA,151015.00,3349.1530107,N,11701.1188111,W,4,25,0.7,454.672,M,-32.4,M,1.0,0417*6C
$GNGGA,151020.00,3349.1463870,N,11701.1188026,W,4,25,0.6,454.630,M,-32.4,M,2.0,0417*65
$GNGGA,151025.00,3349.1397579,N,11701.1188061,W,4,25,0.5,454.633,M,-32.4,M,1.0,0417*68
$GNGGA,151030.00,3349.1331338,N,11701.1188014,W,4,25,0.7,454.595,M,-32.4,M,1.0,0417*6C
$GNGGA,151035.00,3349.1265000,N,11701.1187980,W,4,24,0.7,454.568,M,-32.4,M,1.0,0417*69
$GNGGA,151040.00,3349.1198937,N,11701.1188021,W,4,24,0.6,454.591,M,-32.4,M,1.0,0417*6D
$GNGGA,151045.00,3349.1132501,N,11701.1187959,W,4,24,0.6,454.545,M,-32.4,M,1.0,0417*61
$GNGGA,151050.00,3349.1066240,N,11701.1187872,W,4,23,0.6,454.507,M,-32.4,M,3.0,0417*6C
$GNGGA,151055.00,3349.0999992,N,11701.1188027,W,4,22,0.6,454.510,M,-32.4,M,1.0,0417*67
$GNGGA,151100.00,3349.0933680,N,11701.1187959,W,4,22,0.6,454.486,M,-32.4,M,1.0,0417*6B
$GNGGA,151105.00,3349.0867500,N,11701.1188049,W,4,22,0.8,454.446,M,-32.4,M,1.0,0417*60
$GNGGA,151110.00,3349.0801190,N,11701.1187950,W,4,23,0.6,454.429,M,-32.4,M,1.0,0417*61
$GNGGA,151115.00,3349.0734930,N,11701.1187982,W,4,23,0.7,454.398,M,-32.4,M,1.0,0417*6C
$GNGGA,151120.00,3349.0668727,N,11701.1187919,W,4,23,0.6,454.403,M,-32.4,M,1.0,0417*6C
$GNGGA,151125.00,3349.0602445,N,11701.1187946,W,4,23,0.6,454.359,M,-32.4,M,2.0,0417*63
$GNGGA,151130.00,3349.0536114,N,11701.1187976,W,4,23,0.6,454.357,M,-32.4,M,1.0,0417*6C
$GNGGA,151135.00,3349.0469855,N,11701.1187944,W,4,24,0.6,454.329,M,-32.4,M,2.0,0417*62
$GNGGA,151140.00,3349.0403721,N,11701.1188000,W,4,24,0.6,454.284,M,-32.4,M,3.0,0417*61
$GNGGA,151145.00,3349.0337393,N,11701.1187969,W,4,24,0.7,454.287,M,-32.4,M,1.0,0417*60
$GNGGA,151150.00,3349.0271152,N,11701.1187995,W,4,24,0.6,454.254,M,-32.4,M,1.0,0417*64
$GNGGA,151155.00,3349.0204786,N,11701.1187965,W,4,24,0.7,454.211,M,-32.4,M,1.0,0417*63
$GNGGA,151200.00,3349.0138586,N,11701.1187849,W,4,23,0.5,454.182,M,-32.4,M,1.0,0417*6D
$GNGGA,151205.00,3349.0072344,N,11701.1187966,W,4,23,0.7,454.172,M,-32.4,M,2.0,0417*6D
$GNGGA,151210.00,3349.0006044,N,11701.1187950,W,4,23,0.7,454.181,M,-32.4,M,3.0,0417*61
$GNGGA,151215.00,3348.9939863,N,11701.1187912,W,4,23,0.7,454.145,M,-32.4,M,2.0,0417*6B
$GNGGA,151220.00,3348.9873556,N,11701.1187993,W,4,23,0.7,454.130,M,-32.4,M,1.0,0417*61
$GNGGA,151225.00,3348.9825601,N,11701.1185691,W,4,23,0.6,454.098,M,-32.4,M,1.0,0417*6B
$GNGGA,151230.00,3348.9801809,N,11701.1181062,W,4,24,0.5,454.106,M,-32.4,M,2.0,0417*60
$GNZDA,151235.00,13,01,2026,00,00*7C
$GNGGA,151235.00,3348.9791415,N,11701.1176614,W,4,24,0.5,454.100,M,-32.4,M,1.0,0417*68
$GNGGA,151240.00,3348.9798207,N,11701.1171974,W,4,23,0.7,454.109,M,-32.4,M,1.0,0417*64
$GNGGA,151245.00,3348.9819853,N,11701.1167467,W,4,22,0.5,454.100,M,-32.4,M,2.0,0417*6D
$GNGGA,151250.00,3348.9859478,N,11701.1164311,W,4,22,0.8,454.116,M,-32.4,M,1.0,0417*64
$GNGGA,151255.00,3348.9925756,N,11701.1164292,W,4,21,0.7,454.115,M,-32.4,M,1.0,0417*61
$GNGGA,151300.00,3348.9991992,N,11701.1164258,W,4,20,0.7,454.159,M,-32.4,M,1.0,0417*66
$GNGGA,151305.00,3349.0058265,N,11701.1164256,W,4,20,0.7,454.183,M,-32.4,M,1.0,0417*6D
$GNGGA,151310.00,3349.0124496,N,11701.1164203,W,4,20,0.6,454.212,M,-32.4,M,1.0,0417*63
$GNGGA,151315.00,3349.0190784,N,11701.1164266,W,4,19,0.6,454.215,M,-32.4,M,2.0,0417*64
$GNGGA,151320.00,3349.0257024,N,11701.1164216,W,4,19,0.7,454.271,M,-32.4,M,1.0,0417*60
$GNGGA,151325.00,3349.0323341,N,11701.1164329,W,4,20,0.7,454.273,M,-32.4,M,3.0,0417*60
$GNGGA,151330.00,3349.0389638,N,11701.1164215,W,4,21,0.6,454.285,M,-32.4,M,1.0,0417*6A
$GNGGA,151335.00,3349.0455869,N,11701.1164325,W,4,20,0.7,454.297,M,-32.4,M,1.0,0417*62
$GNGGA,151340.00,3349.0522060,N,11701.1164247,W,4,20,0.8,454.342,M,-32.4,M,1.0,0417*63
$GNGGA,151345.00,3349.0588343,N,11701.1164293,W,4,20,0.6,454.339,M,-32.4,M,2.0,0417*6C
$GNGGA,151350.00,3349.0654664,N,11701.1164161,W,4,19,0.6,454.361,M,-32.4,M,1.0,0417*60
$GNGGA,151355.00,3349.0720918,N,11701.1164145,W,4,19,0.6,454.420,M,-32.4,M,2.0,0417*64
$GNGGA,151400.00,3349.0787171,N,11701.1164220,W,4,20,0.6,454.415,M,-32.4,M,1.0,0417*66
$GNGGA,151405.00,3349.0853439,N,11701.1164289,W,4,21,0.6,454.460,M,-32.4,M,1.0,0417*6C
$GNGGA,151410.00,3349.0919693,N,11701.1164174,W,4,21,0.7,454.470,M,-32.4,M,1.0,0417*64
$GNGGA,151415.00,3349.0985981,N,11701.1164210,W,4,22,0.7,454.485,M,-32.4,M,1.0,0417*60
$GNGGA,151420.00,3349.1052172,N,11701.1164287,W,4,22,0.6,454.495,M,-32.4,M,2.0,0417*6D
$GNGGA,151425.00,3349.1118457,N,11701.1164236,W,4,22,0.8,454.549,M,-32.4,M,1.0,0417*62
$GNGGA,151430.00,3349.1184702,N,11701.1164245,W,4,22,0.6,454.541,M,-32.4,M,2.0,0417*61
$GNGGA,151435.00,3349.1251067,N,11701.1164158,W,4,23,0.7,454.574,M,-32.4,M,1.0,0417*61
$GNGGA,151440.00,3349.1317231,N,11701.1164299,W,4,23,0.5,454.619,M,-32.4,M,2.0,0417*66
$GNGGA,151445.00,3349.1383517,N,11701.1164303,W,4,22,0.7,454.586,M,-32.4,M,1.0,0417*6A
$GNGGA,151450.00,3349.1449840,N,11701.1164187,W,4,21,0.6,454.648,M,-32.4,M,1.0,0417*6D
$GNGGA,151455.00,3349.1516035,N,11701.1164208,W,4,21,0.6,454.651,M,-32.4,M,1.0,0417*65
$GNGGA,151500.00,3349.1582311,N,11701.1164157,W,4,20,0.6,454.670,M,-32.4,M,1.0,0417*67
$GNGGA,151505.00,3349.1648503,N,11701.1164258,W,4,21,0.5,454.694,M,-32.4,M,2.0,0417*65
$GNGGA,151510.00,3349.1714856,N,11701.1164311,W,4,22,0.6,454.727,M,-32.4,M,2.0,0417*61
$GNGGA,151515.00,3349.1781069,N,11701.1164295,W,4,21,0.7,454.750,M,-32.4,M,1.0,0417*60
$GNGGA,151520.00,3349.1847391,N,11701.1164206,W,4,21,0.6,454.763,M,-32.4,M,1.0,0417*6C
$GNGGA,151525.00,3349.1913553,N,11701.1164186,W,4,21,0.6,454.799,M,-32.4,M,1.0,0417*6F
$GNGGA,151530.00,3349.1979871,N,11701.1164295,W,4,21,0.6,454.800,M,-32.4,M,1.0,0417*64
$GNGGA,151535.00,3349.2022157,N,11701.1161286,W,4,21,0.6,454.831,M,-32.4,M,1.0,0417*6D
$GNGGA,151540.00,3349.2044393,N,11701.1156649,W,4,21,0.6,454.824,M,-32.4,M,1.0,0417*62
$GNGGA,151545.00,3349.2052296,N,11701.1152155,W,4,22,0.7,454.834,M,-32.4,M,1.0,0417*69
$GNGGA,151550.00,3349.2043021,N,11701.1147663,W,4,22,0.6,454.833,M,-32.4,M,1.0,0417*63
$GNGGA,151555.00,3349.2019795,N,11701.1142972,W,4,23,0.6,454.844,M,-32.4,M,1.0,0417*6A
$GNGGA,151600.00,3349.1974524,N,11701.1140391,W,4,22,0.6,454.820,M,-32.4,M,1.0,0417*66
$GNGGA,151605.00,3349.1908222,N,11701.1140472,W,4,22,0.6,454.760,M,-32.4,M,1.0,0417*68
$GNGGA,151610.00,3349.1841935,N,11701.1140396,W,4,22,0.5,454.758,M,-32.4,M,2.0,0417*6B
$GNGGA,151615.00,3349.1775629,N,11701.1140498,W,4,22,0.7,454.725,M,-32.4,M,1.0,0417*66
$GNGGA,151620.00,3349.1709384,N,11701.1140460,W,4,21,0.7,454.720,M,-32.4,M,1.0,0417*68
$GNGGA,151625.00,3349.1643198,N,11701.1140394,W,4,22,0.6,454.709,M,-32.4,M,3.0,0417*6A
$GNGGA,151630.00,3349.1576827,N,11701.1140433,W,4,21,0.8,454.670,M,-32.4,M,1.0,0417*6C
$GNGGA,151635.00,3349.1510597,N,11701.1140477,W,4,21,0.7,454.665,M,-32.4,M,1.0,0417*64
$GNGGA,151640.00,3349.1444318,N,11701.1140432,W,4,21,0.8,454.621,M,-32.4,M,1.0,0417*69
$GNGGA,151645.00,3349.1378147,N,11701.1140486,W,4,22,0.6,454.596,M,-32.4,M,3.0,0417*63
$GNGGA,151650.00,3349.1311778,N,11701.1140575,W,4,22,0.7,454.607,M,-32.4,M,1.0,0417*67
$GNGGA,151655.00,3349.1245642,N,11701.1140431,W,4,21,0.6,454.567,M,-32.4,M,1.0,0417*6C
$GNGGA,151700.00,3349.1179346,N,11701.1140509,W,4,22,0.6,454.551,M,-32.4,M,2.0,0417*6F
$GNGGA,151705.00,3349.1113072,N,11701.1140432,W,4,22,0.6,454.519,M,-32.4,M,1.0,0417*64
$GNGGA,151710.00,3349.1046792,N,11701.1140483,W,4,23,0.7,454.485,M,-32.4,M,1.0,0417*66
$GNGGA,151715.00,3349.0980538,N,11701.1140450,W,4,22,0.6,454.455,M,-32.4,M,1.0,0417*60
$GNGGA,151720.00,3349.0914373,N,11701.1140475,W,4,22,0.6,454.459,M,-32.4,M,1.0,0417*69
$GNGGA,151725.00,3349.0847975,N,11701.1140641,W,4,22,0.6,454.427,M,-32.4,M,2.0,0417*68
$GNGGA,151730.00,3349.0781676,N,11701.1140559,W,4,21,0.5,454.410,M,-32.4,M,1.0,0417*68
$GNZDA,151735.00,13,01,2026,00,00*79
$GNGGA,151735.00,3349.0715556,N,11701.1140448,W,4,21,0.8,454.404,M,-32.4,M,1.0,0417*68
$GNGGA,151740.00,3349.0649164,N,11701.1140569,W,4,20,0.6,454.377,M,-32.4,M,1.0,0417*69
$GNGGA,151745.00,3349.0582958,N,11701.1140398,W,4,20,0.8,454.370,M,-32.4,M,1.0,0417*6E
$GNGGA,151750.00,3349.0516700,N,11701.1140615,W,4,20,0.6,454.347,M,-32.4,M,1.0,0417*6E
$GNGGA,151755.00,3349.0450455,N,11701.1140451,W,4,20,0.7,454.311,M,-32.4,M,1.0,0417*6B
$GNGGA,151800.00,3349.0384146,N,11701.1140480,W,4,20,0.7,454.257,M,-32.4,M,2.0,0417*61
$GNGGA,151805.00,3349.0317817,N,11701.1140455,W,4,20,0.6,454.241,M,-32.4,M,2.0,0417*6D
$GNGGA,151810.00,3349.0251662,N,11701.1140483,W,4,21,0.6,454.242,M,-32.4,M,1.0,0417*6C
$GNGGA,151815.00,3349.0185346,N,11701.1140571,W,4,21,0.6,454.200,M,-32.4,M,2.0,0417*69
$GNGGA,151820.00,3349.0119083,N,11701.1140499,W,4,22,0.6,454.198,M,-32.4,M,1.0,0417*65
$GNGGA,151825.00,3349.0052878,N,11701.1140519,W,4,23,0.7,454.172,M,-32.4,M,1.0,0417*6F
$GNGGA,151830.00,3348.9986656,N,11701.1140578,W,4,23,0.6,454.143,M,-32.4,M,1.0,0417*65
$GNGGA,151835.00,3348.9920347,N,11701.1140426,W,4,23,0.8,454.110,M,-32.4,M,1.0,0417*6B
$GNGGA,151840.00,3348.9854043,N,11701.1140539,W,4,24,0.7,454.099,M,-32.4,M,2.0,0417*68
$GNGGA,151845.00,3348.9817705,N,11701.1136883,W,4,25,0.6,454.078,M,-32.4,M,3.0,0417*6C
$GNGGA,151850.00,3348.9797064,N,11701.1132288,W,4,25,0.6,454.077,M,-32.4,M,2.0,0417*64
$GNGGA,151855.00,3348.9791548,N,11701.1127733,W,4,25,0.5,454.112,M,-32.4,M,1.0,0417*6F
$GNGGA,151900.00,3348.9803351,N,11701.1123277,W,4,25,0.6,454.088,M,-32.4,M,1.0,0417*64
$GNGGA,151905.00,3348.9827938,N,11701.1118634,W,4,25,0.7,454.075,M,-32.4,M,2.0,0417*69
$GNGGA,151910.00,3348.9878900,N,11701.1116759,W,4,25,0.6,454.105,M,-32.4,M,3.0,0417*6E
$GNGGA,151915.00,3348.9945192,N,11701.1116727,W,4,25,0.7,454.134,M,-32.4,M,1.0,0417*6F
$GNGGA,151920.00,3349.0011413,N,11701.1116734,W,4,25,0.6,454.144,M,-32.4,M,1.0,0417*61
$GNGGA,151925.00,3349.0077721,N,11701.1116790,W,4,25,0.5,454.177,M,-32.4,M,1.0,0417*6B
$GNGGA,151930.00,3349.0144036,N,11701.1116642,W,4,25,0.6,454.207,M,-32.4,M,1.0,0417*66
$GNGGA,151935.00,3349.0210268,N,11701.1116741,W,4,25,0.7,454.223,M,-32.4,M,1.0,0417*6D
$GNGGA,151940.00,3349.0276457,N,11701.1116753,W,4,24,0.5,454.241,M,-32.4,M,1.0,0417*61
$GNGGA,151945.00,3349.0342786,N,11701.1116743,W,4,25,0.6,454.262,M,-32.4,M,1.0,0417*6F
$GNGGA,151950.00,3349.0409081,N,11701.1116740,W,4,25,0.6,454.285,M,-32.4,M,1.0,0417*69
$GNGGA,151955.00,3349.0475349,N,11701.1116778,W,4,25,0.5,454.293,M,-32.4,M,2.0,0417*6C
$GNGGA,152000.00,3349.0541528,N,11701.1116811,W,4,25,0.6,454.329,M,-32.4,M,1.0,0417*61
$GNGGA,152005.00,3349.0607907,N,11701.1116737,W,4,25,0.7,454.350,M,-32.4,M,2.0,0417*63
$GNGGA,152010.00,3349.0674122,N,11701.1116809,W,4,24,0.6,454.369,M,-32.4,M,1.0,0417*67
$GNGGA,152015.00,3349.0740274,N,11701.1116684,W,4,23,0.7,454.404,M,-32.4,M,2.0,0417*66
$GNGGA,152020.00,3349.0806627,N,11701.1116810,W,4,22,0.6,454.412,M,-32.4,M,1.0,0417*68
$GNGGA,152025.00,3349.0872987,N,11701.1116788,W,4,23,0.6,454.433,M,-32.4,M,2.0,0417*64
$GNGGA,152030.00,3349.0939118,N,11701.1116646,W,4,23,0.6,454.462,M,-32.4,M,1.0,0417*64
$GNGGA,152035.00,3349.1005405,N,11701.1116655,W,4,24,0.7,454.486,M,-32.4,M,1.0,0417*61
$GNGGA,152040.00,3349.1071730,N,11701.1116780,W,4,25,0.7,454.495,M,-32.4,M,3.0,0417*6D
$GNGGA,152045.00,3349.1138033,N,11701.1116814,W,4,24,0.7,454.527,M,-32.4,M,1.0,0417*69
$GNGGA,152050.00,3349.1204198,N,11701.1116755,W,4,23,0.6,454.552,M,-32.4,M,3.0,0417*6D
$GNGGA,152055.00,3349.1270428,N,11701.1116720,W,4,23,0.8,454.575,M,-32.4,M,3.0,0417*6C
$GNGGA,152100.00,3349.1336700,N,11701.1116845,W,4,24,0.6,454.594,M,-32.4,M,1.0,0417*6F
$GNGGA,152105.00,3349.1402908,N,11701.1116788,W,4,24,0.5,454.611,M,-32.4,M,3.0,0417*6D

… (the rest is in the original file)
```

## T2\_position\_log\_0113-0114.nmea.txt

[Open the file](inputs/T2_position_log_0113-0114.nmea.txt) · text, 917 KB

```
# Halden GR-350 position log  export V10 display
# machine=WDF T2  sn=GR35-2503-01191  fw=5.1.3  interval=5s  sentences=GGA,ZDA  time=UTC
# --- file 1 of 2  2026-01-13 ---
$GNZDA,152140.00,13,01,2026,00,00*7E
$GNGGA,152140.00,3348.9854569,N,11701.4540367,W,1,21,0.6,454.907,M,-32.4,M,,*42
$GNGGA,152145.00,3348.9837385,N,11701.4524431,W,5,22,0.7,454.275,M,-32.4,M,1.0,0417*65
$GNGGA,152150.00,3348.9840162,N,11701.4526204,W,5,21,0.7,454.686,M,-32.4,M,2.0,0417*60
$GNGGA,152155.00,3348.9840924,N,11701.4524775,W,5,22,0.8,455.084,M,-32.4,M,2.0,0417*67
$GNGGA,152200.00,3348.9839705,N,11701.4526365,W,5,23,0.6,454.825,M,-32.4,M,1.0,0417*6E
$GNGGA,152205.00,3348.9840343,N,11701.4525256,W,5,24,0.6,454.945,M,-32.4,M,8.0,0417*68
$GNGGA,152210.00,3348.9839982,N,11701.4525809,W,5,24,0.5,454.323,M,-32.4,M,2.0,0417*66
$GNGGA,152215.00,3348.9839197,N,11701.4524947,W,5,24,0.6,454.821,M,-32.4,M,2.0,0417*6F
$GNGGA,152220.00,3348.9840335,N,11701.4528178,W,5,25,0.6,455.282,M,-32.4,M,6.0,0417*62
$GNGGA,152225.00,3348.9840059,N,11701.4526637,W,4,25,0.6,454.726,M,-32.4,M,1.0,0417*60
$GNGGA,152230.00,3348.9840036,N,11701.4526684,W,4,25,0.8,454.722,M,-32.4,M,2.0,0417*6C
$GNGGA,152235.00,3348.9840052,N,11701.4526675,W,4,24,0.7,454.735,M,-32.4,M,2.0,0417*6D
$GNGGA,152240.00,3348.9840007,N,11701.4526672,W,4,24,0.5,454.730,M,-32.4,M,2.0,0417*6F
$GNGGA,152245.00,3348.9839975,N,11701.4526605,W,4,23,0.8,454.706,M,-32.4,M,2.0,0417*67
$GNGGA,152250.00,3348.9839984,N,11701.4526616,W,4,23,0.7,454.738,M,-32.4,M,1.0,0417*6E
$GNGGA,152255.00,3348.9840011,N,11701.4526583,W,4,23,0.7,454.700,M,-32.4,M,2.0,0417*67
$GNGGA,152300.00,3348.9839996,N,11701.4526620,W,4,23,0.6,454.737,M,-32.4,M,2.0,0417*61
$GNGGA,152305.00,3348.9839925,N,11701.4526669,W,4,23,0.6,454.746,M,-32.4,M,1.0,0417*64
$GNGGA,152310.00,3348.9839980,N,11701.4526662,W,4,23,0.6,454.719,M,-32.4,M,1.0,0417*6E
$GNGGA,152315.00,3348.9840024,N,11701.4526670,W,4,24,0.8,454.733,M,-32.4,M,1.0,0417*60
$GNGGA,152320.00,3348.9840046,N,11701.4526657,W,4,24,0.7,454.725,M,-32.4,M,2.0,0417*6C
$GNGGA,152325.00,3348.9840004,N,11701.4526562,W,4,24,0.8,454.730,M,-32.4,M,3.0,0417*60
$GNGGA,152330.00,3348.9840038,N,11701.4526688,W,4,25,0.6,454.724,M,-32.4,M,1.0,0417*64
$GNGGA,152335.00,3348.9839955,N,11701.4526665,W,4,25,0.6,454.715,M,-32.4,M,1.0,0417*6C
$GNGGA,152340.00,3348.9839990,N,11701.4526735,W,4,25,0.7,454.724,M,-32.4,M,1.0,0417*60
$GNGGA,152345.00,3348.9840102,N,11701.4526670,W,4,25,0.6,454.708,M,-32.4,M,1.0,0417*67
$GNGGA,152350.00,3348.9839977,N,11701.4526609,W,4,25,0.6,454.714,M,-32.4,M,3.0,0417*66
$GNGGA,152355.00,3348.9840054,N,11701.4526642,W,4,25,0.7,454.713,M,-32.4,M,3.0,0417*6C
$GNGGA,152400.00,3348.9840028,N,11701.4526632,W,4,25,0.6,454.722,M,-32.4,M,1.0,0417*66
$GNGGA,152405.00,3348.9840036,N,11701.4526582,W,4,25,0.5,454.734,M,-32.4,M,1.0,0417*60
$GNGGA,152410.00,3348.9839937,N,11701.4526603,W,4,25,0.6,454.714,M,-32.4,M,1.0,0417*69
$GNGGA,152415.00,3348.9840052,N,11701.4526682,W,4,25,0.5,454.727,M,-32.4,M,2.0,0417*61
$GNGGA,152420.00,3348.9840039,N,11701.4526599,W,4,25,0.7,454.738,M,-32.4,M,2.0,0417*6F
$GNGGA,152425.00,3348.9840023,N,11701.4526650,W,4,25,0.5,454.735,M,-32.4,M,2.0,0417*68
$GNGGA,152430.00,3348.9840000,N,11701.4526688,W,4,25,0.7,454.730,M,-32.4,M,1.0,0417*6C
$GNGGA,152435.00,3348.9840014,N,11701.4526663,W,4,25,0.6,454.716,M,-32.4,M,1.0,0417*6C
$GNGGA,152440.00,3348.9839947,N,11701.4526589,W,4,25,0.7,454.713,M,-32.4,M,2.0,0417*6F
$GNGGA,152445.00,3348.9839942,N,11701.4526685,W,4,25,0.7,454.699,M,-32.4,M,2.0,0417*63
$GNGGA,152450.00,3348.9839987,N,11701.4526678,W,4,25,0.7,454.722,M,-32.4,M,2.0,0417*6D
$GNGGA,152455.00,3348.9839975,N,11701.4526608,W,4,25,0.8,454.728,M,-32.4,M,2.0,0417*67
$GNGGA,152500.00,3348.9840001,N,11701.4526586,W,4,25,0.7,454.733,M,-32.4,M,1.0,0417*61
$GNGGA,152505.00,3348.9839929,N,11701.4526692,W,4,25,0.5,454.737,M,-32.4,M,1.0,0417*69
$GNGGA,152510.00,3348.9840085,N,11701.4526638,W,4,24,0.7,454.720,M,-32.4,M,1.0,0417*69
$GNGGA,152515.00,3348.9839934,N,11701.4526596,W,4,24,0.7,454.686,M,-32.4,M,1.0,0417*6B
$GNGGA,152520.00,3348.9892976,N,11701.4526783,W,4,23,0.6,454.738,M,-32.4,M,3.0,0417*6C
$GNGGA,152525.00,3348.9959274,N,11701.4526734,W,4,24,0.7,454.774,M,-32.4,M,1.0,0417*66
$GNGGA,152530.00,3349.0025593,N,11701.4526707,W,4,24,0.6,454.787,M,-32.4,M,1.0,0417*6B
$GNGGA,152535.00,3349.0091821,N,11701.4526773,W,4,23,0.8,454.813,M,-32.4,M,2.0,0417*6E
$GNGGA,152540.00,3349.0158182,N,11701.4526671,W,4,23,0.6,454.818,M,-32.4,M,1.0,0417*6D
$GNGGA,152545.00,3349.0224273,N,11701.4526663,W,4,24,0.6,454.883,M,-32.4,M,1.0,0417*6B
$GNGGA,152550.00,3349.0290556,N,11701.4526611,W,4,23,0.7,454.880,M,-32.4,M,1.0,0417*60
$GNGGA,152555.00,3349.0356853,N,11701.4526685,W,4,22,0.8,454.886,M,-32.4,M,3.0,0417*61
$GNGGA,152600.00,3349.0423069,N,11701.4526683,W,4,21,0.7,454.909,M,-32.4,M,3.0,0417*6A
$GNGGA,152605.00,3349.0489355,N,11701.4526698,W,4,22,0.6,454.946,M,-32.4,M,3.0,0417*60
$GNGGA,152610.00,3349.0555636,N,11701.4526747,W,4,21,0.6,454.944,M,-32.4,M,2.0,0417*67
$GNGGA,152615.00,3349.0621852,N,11701.4526638,W,4,22,0.7,454.979,M,-32.4,M,1.0,0417*68
$GNGGA,152620.00,3349.0688225,N,11701.4526601,W,4,22,0.6,454.991,M,-32.4,M,1.0,0417*6A
$GNGGA,152625.00,3349.0754410,N,11701.4526615,W,4,21,0.7,455.027,M,-32.4,M,1.0,0417*6D
$GNGGA,152630.00,3349.0820655,N,11701.4526605,W,4,21,0.7,455.051,M,-32.4,M,3.0,0417*64
$GNGGA,152635.00,3349.0886888,N,11701.4526472,W,4,22,0.6,455.053,M,-32.4,M,3.0,0417*61
$GNZDA,152640.00,13,01,2026,00,00*79
$GNGGA,152640.00,3349.0953173,N,11701.4526645,W,4,22,0.8,455.117,M,-32.4,M,1.0,0417*6C
$GNGGA,152645.00,3349.1019472,N,11701.4526616,W,4,22,0.5,455.130,M,-32.4,M,1.0,0417*65
$GNGGA,152650.00,3349.1085822,N,11701.4526664,W,4,22,0.7,455.152,M,-32.4,M,1.0,0417*6E
$GNGGA,152655.00,3349.1151962,N,11701.4526608,W,4,22,0.6,455.153,M,-32.4,M,2.0,0417*6F
$GNGGA,152700.00,3349.1218290,N,11701.4526630,W,4,22,0.8,455.176,M,-32.4,M,1.0,0417*67
$GNGGA,152705.00,3349.1284633,N,11701.4526580,W,4,22,0.7,455.226,M,-32.4,M,1.0,0417*6B
$GNGGA,152710.00,3349.1350729,N,11701.4526674,W,4,21,0.5,455.231,M,-32.4,M,3.0,0417*60
$GNGGA,152715.00,3349.1417081,N,11701.4526595,W,4,21,0.6,455.241,M,-32.4,M,2.0,0417*6D
$GNGGA,152720.00,3349.1483280,N,11701.4526673,W,4,21,0.6,455.270,M,-32.4,M,1.0,0417*6F
$GNGGA,152725.00,3349.1549625,N,11701.4526575,W,4,21,0.6,455.296,M,-32.4,M,1.0,0417*6B
$GNGGA,152730.00,3349.1615881,N,11701.4526710,W,4,21,0.7,455.332,M,-32.4,M,2.0,0417*69
$GNGGA,152735.00,3349.1682094,N,11701.4526663,W,4,21,0.6,455.329,M,-32.4,M,2.0,0417*60
$GNGGA,152740.00,3349.1748348,N,11701.4526623,W,4,20,0.5,455.370,M,-32.4,M,1.0,0417*6E
$GNGGA,152745.00,3349.1814589,N,11701.4526582,W,4,20,0.7,455.371,M,-32.4,M,2.0,0417*6E
$GNGGA,152750.00,3349.1880874,N,11701.4526691,W,4,20,0.7,455.411,M,-32.4,M,1.0,0417*6B
$GNGGA,152755.00,3349.1947161,N,11701.4526603,W,4,20,0.7,455.402,M,-32.4,M,3.0,0417*62
$GNGGA,152800.00,3349.2007997,N,11701.4525914,W,4,20,0.5,455.442,M,-32.4,M,2.0,0417*6F
$GNGGA,152805.00,3349.2034865,N,11701.4521450,W,4,20,0.7,455.458,M,-32.4,M,3.0,0417*67
$GNGGA,152810.00,3349.2050573,N,11701.4516866,W,4,20,0.8,455.477,M,-32.4,M,1.0,0417*66
$GNGGA,152815.00,3349.2049664,N,11701.4512276,W,4,21,0.7,455.433,M,-32.4,M,2.0,0417*6C
$GNGGA,152820.00,3349.2032636,N,11701.4507712,W,4,21,0.6,455.449,M,-32.4,M,2.0,0417*6E
$GNGGA,152825.00,3349.2005190,N,11701.4503214,W,4,21,0.8,455.426,M,-32.4,M,2.0,0417*64
$GNGGA,152830.00,3349.1940992,N,11701.4502869,W,4,21,0.7,455.422,M,-32.4,M,1.0,0417*68
$GNGGA,152835.00,3349.1874681,N,11701.4502884,W,4,21,0.5,455.414,M,-32.4,M,1.0,0417*62
$GNGGA,152840.00,3349.1808465,N,11701.4502900,W,4,20,0.8,455.388,M,-32.4,M,1.0,0417*60
$GNGGA,152845.00,3349.1742128,N,11701.4502909,W,4,21,0.6,455.354,M,-32.4,M,1.0,0417*6F
$GNGGA,152850.00,3349.1675901,N,11701.4502901,W,4,21,0.6,455.314,M,-32.4,M,1.0,0417*61
$GNGGA,152855.00,3349.1609628,N,11701.4502958,W,4,22,0.8,455.319,M,-32.4,M,1.0,0417*67
$GNGGA,152900.00,3349.1543338,N,11701.4502882,W,4,22,0.8,455.281,M,-32.4,M,1.0,0417*69
$GNGGA,152905.00,3349.1477138,N,11701.4502942,W,4,22,0.6,455.260,M,-32.4,M,1.0,0417*64
$GNGGA,152910.00,3349.1410782,N,11701.4502853,W,4,22,0.6,455.238,M,-32.4,M,2.0,0417*69
$GNGGA,152915.00,3349.1344569,N,11701.4502977,W,4,22,0.5,455.212,M,-32.4,M,1.0,0417*62
$GNGGA,152920.00,3349.1278294,N,11701.4502885,W,4,23,0.6,455.194,M,-32.4,M,1.0,0417*6C
$GNGGA,152925.00,3349.1212087,N,11701.4502913,W,4,23,0.8,455.182,M,-32.4,M,2.0,0417*61
$GNGGA,152930.00,3349.1145711,N,11701.4502921,W,4,23,0.6,455.141,M,-32.4,M,3.0,0417*6D
$GNGGA,152935.00,3349.1079520,N,11701.4502777,W,4,23,0.6,455.126,M,-32.4,M,1.0,0417*68
$GNGGA,152940.00,3349.1013276,N,11701.4502828,W,4,24,0.8,455.106,M,-32.4,M,1.0,0417*6C
$GNGGA,152945.00,3349.0946999,N,11701.4502869,W,4,24,0.7,455.074,M,-32.4,M,2.0,0417*66
$GNGGA,152950.00,3349.0880755,N,11701.4502887,W,4,24,0.7,455.064,M,-32.4,M,1.0,0417*65
$GNGGA,152955.00,3349.0814514,N,11701.4502865,W,4,24,0.7,455.016,M,-32.4,M,1.0,0417*63
$GNGGA,153000.00,3349.0748215,N,11701.4502786,W,4,24,0.8,455.019,M,-32.4,M,1.0,0417*69
$GNGGA,153005.00,3349.0681989,N,11701.4502887,W,4,24,0.5,455.014,M,-32.4,M,1.0,0417*68
$GNGGA,153010.00,3349.0615652,N,11701.4502853,W,4,24,0.6,454.998,M,-32.4,M,2.0,0417*6D
$GNGGA,153015.00,3349.0549497,N,11701.4502907,W,4,23,0.7,454.967,M,-32.4,M,2.0,0417*6F
$GNGGA,153020.00,3349.0483226,N,11701.4502939,W,4,22,0.5,454.954,M,-32.4,M,1.0,0417*6F
$GNGGA,153025.00,3349.0416887,N,11701.4502895,W,4,22,0.5,454.900,M,-32.4,M,2.0,0417*62
$GNGGA,153030.00,3349.0350618,N,11701.4502880,W,4,22,0.6,454.902,M,-32.4,M,2.0,0417*6E
$GNGGA,153035.00,3349.0284387,N,11701.4502928,W,4,23,0.5,454.863,M,-32.4,M,1.0,0417*64
$GNGGA,153040.00,3349.0218145,N,11701.4502847,W,4,23,0.6,454.852,M,-32.4,M,2.0,0417*65
$GNGGA,153045.00,3349.0151875,N,11701.4502831,W,4,23,0.6,454.828,M,-32.4,M,1.0,0417*6B
$GNGGA,153050.00,3349.0085529,N,11701.4502930,W,4,23,0.6,454.810,M,-32.4,M,2.0,0417*6B
$GNGGA,153055.00,3349.0019398,N,11701.4502914,W,4,23,0.6,454.777,M,-32.4,M,1.0,0417*6C
$GNGGA,153100.00,3348.9953034,N,11701.4502873,W,4,22,0.7,454.764,M,-32.4,M,1.0,0417*65
$GNGGA,153105.00,3348.9886847,N,11701.4502872,W,4,21,0.5,454.742,M,-32.4,M,1.0,0417*61
$GNGGA,153110.00,3348.9831466,N,11701.4501438,W,4,21,0.6,454.720,M,-32.4,M,2.0,0417*63
$GNGGA,153115.00,3348.9805613,N,11701.4496997,W,4,21,0.7,454.707,M,-32.4,M,1.0,0417*61
$GNGGA,153120.00,3348.9792111,N,11701.4492391,W,4,21,0.6,454.701,M,-32.4,M,3.0,0417*6E
$GNGGA,153125.00,3348.9795456,N,11701.4487846,W,4,22,0.6,454.698,M,-32.4,M,1.0,0417*6F
$GNGGA,153130.00,3348.9814675,N,11701.4483284,W,4,22,0.7,454.702,M,-32.4,M,2.0,0417*6E
$GNGGA,153135.00,3348.9846213,N,11701.4479093,W,4,21,0.7,454.732,M,-32.4,M,3.0,0417*68
$GNZDA,153140.00,13,01,2026,00,00*7F
$GNGGA,153140.00,3348.9912594,N,11701.4479175,W,4,21,0.8,454.743,M,-32.4,M,2.0,0417*63
$GNGGA,153145.00,3348.9978816,N,11701.4479158,W,4,21,0.7,454.761,M,-32.4,M,1.0,0417*6E
$GNGGA,153150.00,3349.0045023,N,11701.4479130,W,4,21,0.6,454.771,M,-32.4,M,1.0,0417*65
$GNGGA,153155.00,3349.0111250,N,11701.4479192,W,4,21,0.6,454.826,M,-32.4,M,2.0,0417*60
$GNGGA,153200.00,3349.0177496,N,11701.4479225,W,4,21,0.8,454.823,M,-32.4,M,1.0,0417*68
$GNGGA,153205.00,3349.0243843,N,11701.4479119,W,4,21,0.5,454.836,M,-32.4,M,1.0,0417*68
$GNGGA,153210.00,3349.0310085,N,11701.4479079,W,4,21,0.7,454.890,M,-32.4,M,1.0,0417*60
$GNGGA,153215.00,3349.0376299,N,11701.4479054,W,4,21,0.5,454.895,M,-32.4,M,1.0,0417*62
$GNGGA,153220.00,3349.0442605,N,11701.4479084,W,4,20,0.6,454.926,M,-32.4,M,1.0,0417*63
$GNGGA,153225.00,3349.0508872,N,11701.4479130,W,4,20,0.8,454.910,M,-32.4,M,1.0,0417*62
$GNGGA,153230.00,3349.0575051,N,11701.4479129,W,4,20,0.7,454.949,M,-32.4,M,2.0,0417*6D
$GNGGA,153235.00,3349.0641362,N,11701.4479174,W,4,20,0.6,454.992,M,-32.4,M,3.0,0417*61
$GNGGA,153240.00,3349.0707688,N,11701.4479079,W,4,21,0.6,455.004,M,-32.4,M,1.0,0417*69
$GNGGA,153245.00,3349.0773890,N,11701.4479154,W,4,21,0.7,455.014,M,-32.4,M,1.0,0417*66
$GNGGA,153250.00,3349.0840103,N,11701.4479211,W,4,21,0.6,455.055,M,-32.4,M,1.0,0417*68
$GNGGA,153255.00,3349.0906414,N,11701.4479224,W,4,20,0.8,455.094,M,-32.4,M,1.0,0417*69
$GNGGA,153300.00,3349.0972695,N,11701.4479113,W,4,20,0.5,455.087,M,-32.4,M,1.0,0417*68
$GNGGA,153305.00,3349.1038980,N,11701.4479163,W,4,20,0.6,455.111,M,-32.4,M,1.0,0417*6A
$GNGGA,153310.00,3349.1105202,N,11701.4479117,W,4,20,0.6,455.137,M,-32.4,M,1.0,0417*67
$GNGGA,153315.00,3349.1171486,N,11701.4479136,W,4,21,0.7,455.169,M,-32.4,M,1.0,0417*63
$GNGGA,153320.00,3349.1237862,N,11701.4479147,W,4,22,0.7,455.173,M,-32.4,M,2.0,0417*6F
$GNGGA,153325.00,3349.1303990,N,11701.4479167,W,4,21,0.8,455.207,M,-32.4,M,1.0,0417*6D
$GNGGA,153330.00,3349.1370326,N,11701.4479013,W,4,21,0.6,455.200,M,-32.4,M,1.0,0417*61
$GNGGA,153335.00,3349.1436484,N,11701.4479139,W,4,22,0.6,455.237,M,-32.4,M,1.0,0417*60
$GNGGA,153340.00,3349.1502754,N,11701.4479131,W,4,21,0.8,455.273,M,-32.4,M,1.0,0417*6F
$GNGGA,153345.00,3349.1569062,N,11701.4479232,W,4,21,0.7,455.292,M,-32.4,M,2.0,0417*66
$GNGGA,153350.00,3349.1635377,N,11701.4479172,W,4,20,0.6,455.295,M,-32.4,M,1.0,0417*6C
$GNGGA,153355.00,3349.1701620,N,11701.4479147,W,4,20,0.7,455.335,M,-32.4,M,1.0,0417*64
$GNGGA,153400.00,3349.1767845,N,11701.4479210,W,4,20,0.6,455.357,M,-32.4,M,2.0,0417*69
$GNGGA,153405.00,3349.1834008,N,11701.4479148,W,4,20,0.6,455.387,M,-32.4,M,3.0,0417*66
$GNGGA,153410.00,3349.1900347,N,11701.4479172,W,4,20,0.8,455.409,M,-32.4,M,1.0,0417*68
$GNGGA,153415.00,3349.1966700,N,11701.4479300,W,4,20,0.6,455.434,M,-32.4,M,3.0,0417*6F
$GNGGA,153420.00,3349.2016517,N,11701.4477089,W,4,20,0.6,455.421,M,-32.4,M,1.0,0417*6A
$GNGGA,153425.00,3349.2040915,N,11701.4472528,W,4,21,0.7,455.449,M,-32.4,M,1.0,0417*67
$GNGGA,153430.00,3349.2052042,N,11701.4467977,W,4,21,0.5,455.456,M,-32.4,M,1.0,0417*65
$GNGGA,153435.00,3349.2046248,N,11701.4463412,W,4,22,0.8,455.407,M,-32.4,M,2.0,0417*6E
$GNGGA,153440.00,3349.2025186,N,11701.4458989,W,4,21,0.6,455.428,M,-32.4,M,3.0,0417*6E
$GNGGA,153445.00,3349.1987776,N,11701.4455500,W,4,21,0.8,455.434,M,-32.4,M,3.0,0417*63
$GNGGA,153450.00,3349.1921420,N,11701.4455451,W,4,21,0.7,455.416,M,-32.4,M,1.0,0417*63
$GNGGA,153455.00,3349.1855196,N,11701.4455428,W,4,21,0.7,455.367,M,-32.4,M,2.0,0417*60
$GNGGA,153500.00,3349.1788912,N,11701.4455366,W,4,20,0.8,455.349,M,-32.4,M,1.0,0417*66
$GNGGA,153505.00,3349.1722737,N,11701.4455425,W,4,20,0.7,455.307,M,-32.4,M,1.0,0417*6F
$GNGGA,153510.00,3349.1656422,N,11701.4455440,W,4,19,0.6,455.321,M,-32.4,M,1.0,0417*62
$GNGGA,153515.00,3349.1590138,N,11701.4455427,W,4,18,0.6,455.292,M,-32.4,M,1.0,0417*69
$GNGGA,153520.00,3349.1523963,N,11701.4455384,W,4,19,0.6,455.275,M,-32.4,M,1.0,0417*67
$GNGGA,153525.00,3349.1457698,N,11701.4455381,W,4,19,0.6,455.221,M,-32.4,M,1.0,0417*6F
$GNGGA,153530.00,3349.1391349,N,11701.4455466,W,4,19,0.7,455.228,M,-32.4,M,1.0,0417*69
$GNGGA,153535.00,3349.1325044,N,11701.4455256,W,4,20,0.7,455.186,M,-32.4,M,1.0,0417*65
$GNGGA,153540.00,3349.1258853,N,11701.4455462,W,4,19,0.5,455.180,M,-32.4,M,1.0,0417*6D
$GNGGA,153545.00,3349.1192553,N,11701.4455413,W,4,18,0.6,455.153,M,-32.4,M,1.0,0417*6A
$GNGGA,153550.00,3349.1126346,N,11701.4455426,W,4,18,0.8,455.141,M,-32.4,M,1.0,0417*68
$GNGGA,153555.00,3349.1060016,N,11701.4455372,W,4,19,0.5,455.127,M,-32.4,M,2.0,0417*61
$GNGGA,153600.00,3349.0993778,N,11701.4455365,W,4,19,0.6,455.092,M,-32.4,M,2.0,0417*63
$GNGGA,153605.00,3349.0927506,N,11701.4455388,W,4,20,0.8,455.062,M,-32.4,M,1.0,0417*69
$GNGGA,153610.00,3349.0861266,N,11701.4455378,W,4,21,0.6,455.051,M,-32.4,M,1.0,0417*6F
$GNGGA,153615.00,3349.0795016,N,11701.4455456,W,4,21,0.5,455.036,M,-32.4,M,1.0,0417*62
$GNGGA,153620.00,3349.0728781,N,11701.4455483,W,4,21,0.6,454.997,M,-32.4,M,2.0,0417*60
$GNGGA,153625.00,3349.0662463,N,11701.4455513,W,4,22,0.5,454.978,M,-32.4,M,1.0,0417*6F
$GNGGA,153630.00,3349.0596249,N,11701.4455393,W,4,22,0.7,454.980,M,-32.4,M,2.0,0417*65
$GNGGA,153635.00,3349.0529942,N,11701.4455423,W,4,23,0.7,454.939,M,-32.4,M,2.0,0417*6B
$GNZDA,153640.00,13,01,2026,00,00*78
$GNGGA,153640.00,3349.0463679,N,11701.4455429,W,4,23,0.6,454.892,M,-32.4,M,1.0,0417*69
$GNGGA,153645.00,3349.0397469,N,11701.4455395,W,4,24,0.5,454.898,M,-32.4,M,1.0,0417*6D
$GNGGA,153650.00,3349.0331118,N,11701.4455358,W,4,24,0.6,454.871,M,-32.4,M,1.0,0417*63
$GNGGA,153655.00,3349.0264972,N,11701.4455583,W,4,24,0.6,454.854,M,-32.4,M,1.0,0417*64
$GNGGA,153700.00,3349.0198569,N,11701.4455390,W,4,25,0.7,454.817,M,-32.4,M,1.0,0417*60
$GNGGA,153705.00,3349.0132355,N,11701.4455393,W,4,25,0.8,454.814,M,-32.4,M,1.0,0417*63
$GNGGA,153710.00,3349.0066176,N,11701.4455434,W,4,25,0.8,454.766,M,-32.4,M,1.0,0417*64
$GNGGA,153715.00,3348.9999822,N,11701.4455415,W,4,24,0.7,454.781,M,-32.4,M,1.0,0417*6C
$GNGGA,153720.00,3348.9933567,N,11701.4455472,W,4,24,0.7,454.751,M,-32.4,M,1.0,0417*6A
$GNGGA,153725.00,3348.9867335,N,11701.4455383,W,4,25,0.7,454.721,M,-32.4,M,2.0,0417*62
$GNGGA,153730.00,3348.9823126,N,11701.4452740,W,4,25,0.6,454.706,M,-32.4,M,1.0,0417*6D
$GNGGA,153735.00,3348.9800143,N,11701.4448150,W,4,25,0.7,454.701,M,-32.4,M,1.0,0417*60
$GNGGA,153740.00,3348.9791345,N,11701.4443631,W,4,25,0.6,454.671,M,-32.4,M,1.0,0417*6D
$GNGGA,153745.00,3348.9799720,N,11701.4438992,W,4,25,0.5,454.679,M,-32.4,M,2.0,0417*65
$GNGGA,153750.00,3348.9822447,N,11701.4434490,W,4,25,0.6,454.704,M,-32.4,M,1.0,0417*64
$GNGGA,153755.00,3348.9865691,N,11701.4431605,W,4,25,0.8,454.707,M,-32.4,M,1.0,0417*6D
$GNGGA,153800.00,3348.9931956,N,11701.4431718,W,4,25,0.6,454.721,M,-32.4,M,1.0,0417*61
$GNGGA,153805.00,3348.9998180,N,11701.4431685,W,4,25,0.5,454.735,M,-32.4,M,3.0,0417*65
$GNGGA,153810.00,3349.0064553,N,11701.4431614,W,4,25,0.6,454.767,M,-32.4,M,2.0,0417*64
$GNGGA,153815.00,3349.0130682,N,11701.4431611,W,4,25,0.6,454.821,M,-32.4,M,1.0,0417*65
$GNGGA,153820.00,3349.0197021,N,11701.4431719,W,4,25,0.5,454.823,M,-32.4,M,3.0,0417*6B
$GNGGA,153825.00,3349.0263297,N,11701.4431594,W,4,25,0.5,454.860,M,-32.4,M,1.0,0417*6B
$GNGGA,153830.00,3349.0329521,N,11701.4431599,W,4,25,0.6,454.883,M,-32.4,M,2.0,0417*6A
$GNGGA,153835.00,3349.0395838,N,11701.4431684,W,4,24,0.6,454.897,M,-32.4,M,1.0,0417*65
$GNGGA,153840.00,3349.0461983,N,11701.4431656,W,4,24,0.8,454.925,M,-32.4,M,1.0,0417*63
$GNGGA,153845.00,3349.0528297,N,11701.4431612,W,4,24,0.6,454.941,M,-32.4,M,2.0,0417*6B
$GNGGA,153850.00,3349.0594577,N,11701.4431639,W,4,25,0.8,454.978,M,-32.4,M,1.0,0417*6E
$GNGGA,153855.00,3349.0660838,N,11701.4431646,W,4,25,0.7,454.982,M,-32.4,M,2.0,0417*64
$GNGGA,153900.00,3349.0727192,N,11701.4431648,W,4,25,0.6,455.008,M,-32.4,M,2.0,0417*6B
$GNGGA,153905.00,3349.0793345,N,11701.4431723,W,4,25,0.8,455.007,M,-32.4,M,1.0,0417*67
$GNGGA,153910.00,3349.0859660,N,11701.4431550,W,4,24,0.6,455.037,M,-32.4,M,2.0,0417*61
$GNGGA,153915.00,3349.0925887,N,11701.4431622,W,4,24,0.7,455.059,M,-32.4,M,2.0,0417*66
$GNGGA,153920.00,3349.0992134,N,11701.4431624,W,4,23,0.6,455.096,M,-32.4,M,1.0,0417*6D
$GNGGA,153925.00,3349.1058428,N,11701.4431683,W,4,23,0.8,455.114,M,-32.4,M,1.0,0417*66
$GNGGA,153930.00,3349.1124696,N,11701.4431687,W,4,22,0.6,455.130,M,-32.4,M,2.0,0417*61
$GNGGA,153935.00,3349.1190891,N,11701.4431709,W,4,21,0.8,455.169,M,-32.4,M,1.0,0417*67
$GNGGA,153940.00,3349.1257286,N,11701.4431674,W,4,21,0.6,455.187,M,-32.4,M,2.0,0417*67
$GNGGA,153945.00,3349.1323605,N,11701.4431707,W,4,21,0.6,455.213,M,-32.4,M,1.0,0417*67
$GNGGA,153950.00,3349.1389711,N,11701.4431712,W,4,20,0.6,455.215,M,-32.4,M,3.0,0417*66
$GNGGA,153955.00,3349.1456048,N,11701.4431650,W,4,21,0.6,455.242,M,-32.4,M,1.0,0417*6B
$GNGGA,154000.00,3349.1522271,N,11701.4431727,W,4,20,0.5,455.245,M,-32.4,M,1.0,0417*6B
$GNGGA,154005.00,3349.1588500,N,11701.4431721,W,4,21,0.8,455.288,M,-32.4,M,3.0,0417*66
$GNGGA,154010.00,3349.1654779,N,11701.4431643,W,4,21,0.8,455.319,M,-32.4,M,1.0,0417*62

… (the rest is in the original file)
```
